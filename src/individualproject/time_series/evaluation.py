"""Prefix-only decisions and sensitivity experiments for daily time series."""
from itertools import combinations, product
import warnings
import numpy as np
import pandas as pd
from scipy.stats import zscore
from statsmodels.tsa.stattools import acf,pacf,adfuller,kpss
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.stats.multitest import multipletests
from statsmodels.tsa.api import VAR
from statsmodels.tsa.seasonal import STL
from arch.unitroot import PhillipsPerron
from sklearn.ensemble import RandomForestRegressor, IsolationForest
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

SCHEMA_VARIABLES=('aircraft','helicopter','tank','APC','field artillery','MRL','drone','naval ship','anti-aircraft warfare','special equipment','vehicles and fuel tanks','cruise missiles')


def require_daily(obj):
    if not isinstance(obj.index,pd.DatetimeIndex) or not obj.index.is_unique or not obj.index.is_monotonic_increasing or not obj.index.equals(pd.date_range(obj.index[0],obj.index[-1],freq='D')):
        raise ValueError('Expected unique, increasing, continuous daily index')


def select_target_prefix(daily_frame,schema_variables,*,raw_differences,fraction=.6,baseline_window=30):
    require_daily(daily_frame)
    if set(schema_variables)-set(daily_frame):raise ValueError('Missing schema columns')
    prefix=daily_frame.loc[:,list(schema_variables)].iloc[:int(fraction*len(daily_frame))]
    raw=raw_differences.reindex(index=prefix.index,columns=schema_variables)
    rows=[]
    for name in schema_variables:
        x=prefix[name]
        eligible=x.notna().all() and x.nunique()>1
        local=(x-x.shift(1).rolling(baseline_window).mean()).dropna()
        value=acf(local,nlags=7)[7] if eligible and len(local)>8 and local.std()>0 else np.nan
        rows.append({'variable':name,'observed_days':x.count(),'coverage_pct':100*x.notna().mean(),'activity_pct':100*x.ne(0).where(x.notna(),False).sum()/max(1,x.count()),'negative_pct':100*raw[name].lt(0).mean(),'eligible':eligible,'ACF7':value})
    table=pd.DataFrame(rows).set_index('variable')
    ranked=table.loc[table.eligible].reset_index().sort_values(['activity_pct','negative_pct','variable'],ascending=[False,True,True])
    candidates=ranked.variable.iloc[:2].tolist()
    if len(candidates)<2 or not np.isfinite(table.loc[candidates,'ACF7']).all():raise ValueError('Need two eligible prefix candidates with defined ACF7')
    target=table.loc[candidates].reset_index().sort_values(['ACF7','activity_pct','variable'],ascending=[False,False,True]).variable.iloc[0]
    table['candidate']=table.index.isin(candidates)
    return {'schema':list(schema_variables),'prefix_index':prefix.index,'table':table,'candidates':candidates,'target':target}


def contiguous_mask(series,fraction=.05):
    require_daily(series);n=len(series);length=round(fraction*n)
    if length<1 or length>n-2:raise ValueError('Gap requires two observed anchors')
    start=1+(n-length-2)//2
    mask=pd.Series(False,index=series.index);mask.iloc[start:start+length]=True
    if series.iloc[[start-1,start+length]].isna().any():raise ValueError('Missing observed gap anchor')
    return mask


def calendar_ljungbox(errors,lag=10):
    require_daily(errors)
    if len(errors)<=lag or not np.isfinite(errors).all():raise ValueError('Insufficient finite daily errors')
    return acorr_ljungbox(errors,lags=[lag],return_df=True).iloc[0]


def impute_all(masked):
    result=pd.DataFrame({'Forward fill':masked.ffill(),'Linear':masked.interpolate(method='linear',limit_area='inside')})
    for degree in (2,3):result[f'Polynomial {degree}']=masked.interpolate(method='polynomial',order=degree,limit_area='inside')
    result['Spline 3']=masked.interpolate(method='spline',order=3,limit_area='inside')
    return result


def imputation_sensitivity(series,*,seeds=(42,43,44),fraction=.05,lb_lag=10):
    require_daily(series);rows=[];masks={}
    for design,seed in [('MCAR',s) for s in seeds]+[('Contiguous',None)]:
        mask=contiguous_mask(series,fraction) if design=='Contiguous' else pd.Series(False,index=series.index)
        if design=='MCAR':mask.iloc[np.random.default_rng(seed).choice(len(series),round(fraction*len(series)),replace=False)]=True
        filled=impute_all(series.mask(mask));points=filled.loc[mask];common=points.dropna().index
        if len(common)==0:raise ValueError('No common imputed dates')
        masks[f'{design}-{seed}']=mask
        errors=points.loc[common].sub(series.loc[common],axis=0)
        for name in filled:
            e=errors[name];p=np.nan;q=np.nan;status='not enough errors'
            if design=='Contiguous' and not common.equals(series.index[mask]):
                status='incomplete masked interval'
            elif len(e)>lb_lag:
                try:
                    lb=calendar_ljungbox(e,lb_lag) if design=='Contiguous' else acorr_ljungbox(e,lags=[lb_lag],return_df=True).iloc[0]
                    q,p=lb['lb_stat'],lb['lb_pvalue'];status='ok'
                except ValueError as exc:status=str(exc)
            rows.append({'Design':design,'Seed':seed,'Method':name,'Masked':int(mask.sum()),'Filled':int(points[name].notna().sum()),'Common':len(common),'MAE':e.abs().mean(),'RMSE':np.sqrt((e**2).mean()),'Ljung-Box Q':q,'Ljung-Box p':p,'Lag unit':'calendar day' if design=='Contiguous' else 'masked position','LB status':status,'Start':common.min(),'End':common.max()})
    table=pd.DataFrame(rows);table['Rank']=table.groupby(['Design','Seed'],dropna=False)['MAE'].rank(method='min')
    return {'metrics':table,'masks':masks}


def flag_agreement(a,b):
    common=pd.concat([a,b],axis=1).dropna().astype(bool)
    left,right=common.iloc[:,0],common.iloc[:,1]
    union=int((left|right).sum());inter=int((left&right).sum())
    return {'Common days':len(common),'Flags A':int(left.sum()),'Flags B':int(right.sum()),'Intersection':inter,'Union':union,'Jaccard':inter/union if union else np.nan,'both_empty':union==0}


def anomaly_sensitivity(series,stl_result,*,seeds=(42,43,44)):
    deseason=series-pd.Series(stl_result.seasonal,index=series.index)
    zs=(deseason-deseason.mean())/deseason.std(ddof=0)
    resid=pd.Series(stl_result.resid,index=series.index);mad=(resid-resid.median()).abs().median()
    if mad<=0:raise ValueError('MAD must be positive')
    score=(resid-resid.median()).abs()/(1.4826*mad)
    flags={};meta={};rows=[]
    for detector,values,thresholds in [('Z-score',zs.abs(),(2.5,3,3.5)),('STL-MAD',score,(3,3.5,4.5))]:
        for threshold in thresholds:
            key=f'{detector}:{threshold}';flags[key]=values.gt(threshold);meta[key]=(detector,threshold,None)
    windows=series.rolling(7).agg(['mean','std','min','max']).dropna()
    for seed,contamination in product(seeds,(.01,.02,.05)):
        model=IsolationForest(n_estimators=200,contamination=contamination,random_state=seed,n_jobs=1)
        key=f'IF:{contamination}:{seed}';flags[key]=pd.Series(model.fit_predict(windows)==-1,index=windows.index);meta[key]=('IF',contamination,seed)
    for key,f in flags.items():rows.append({'Configuration':key,'Detector':meta[key][0],'Threshold':meta[key][1],'Seed':meta[key][2],'Days':len(f),'Flags':int(f.sum()),'Rate':f.mean()})
    within=[{'A':a,'B':b,**flag_agreement(flags[a],flags[b])} for a,b in combinations(flags,2) if meta[a][0]==meta[b][0]]
    base=['Z-score:3','STL-MAD:3.5','IF:0.02:42']
    between=[{'A':a,'B':b,**flag_agreement(flags[a],flags[b])} for a,b in combinations(base,2)]
    return {'counts':pd.DataFrame(rows),'within':pd.DataFrame(within),'between':pd.DataFrame(between),'flags':flags}


def forecast_features(series,lag_order):
    import holidays
    dates=series.index;frame=pd.DataFrame(index=dates)
    for lag in range(1,lag_order+1):frame[f'lag_{lag}']=series.shift(lag)
    for window in (7,30,90):frame=frame.join(series.shift(1).rolling(window).agg(['mean','std','min','max','skew']).add_prefix(f'rolling_{window}_'))
    for name,values,period in [('weekday',dates.day_of_week,7),('month',dates.month-1,12)]:
        frame[name+'_sin']=np.sin(2*np.pi*values/period);frame[name+'_cos']=np.cos(2*np.pi*values/period)
    calendar=holidays.country_holidays('UA',years=range(dates.min().year,dates.max().year+1))
    frame['ukraine_holiday']=[d.date() in calendar for d in dates];frame['feb24_anniversary']=(dates.month==2)&(dates.day==24)
    values=series.to_numpy();components=[]
    for i in range(90,len(series)):
        stl=STL(values[i-90:i],period=7,seasonal=7,robust=True).fit()
        components.append([stl.trend[-1],stl.seasonal[-1],stl.resid[-1]])
    return frame.join(pd.DataFrame(components,index=dates[90:],columns=['stl_trend','stl_seasonal','stl_residual']))


def forecast_ablation(series,*,trees=300):
    require_daily(series);cache={};rows=[];runs={};n=len(series)
    for fraction,end in ((.6,.7),(.7,.8),(.8,1.)):
        start=int(n*fraction);finish=int(n*end);train=series.iloc[:start]
        _,ci=pacf(train,nlags=14,method='ywm',alpha=.05)
        lag=max([i for i,(lo,hi) in enumerate(ci[1:],1) if lo>0 or hi<0],default=1)
        if lag not in cache:cache[lag]=forecast_features(series,lag)
        features=cache[lag];data=features.join(series.rename('target')).iloc[90:finish].dropna()
        fit=data.loc[data.index<series.index[start]];evaluate=data.loc[data.index>=series.index[start]]
        if not evaluate.index.equals(series.index[start:finish]):raise ValueError('Forecast missing common test dates')
        lags=[c for c in features if c.startswith('lag_')];rolling=[c for c in features if c.startswith('rolling_')];stl=[c for c in features if c.startswith('stl_')];cal=[c for c in features if c not in lags+rolling+stl]
        allcols=list(features);groups={'E1 – RF lag':lags,'RF lag+rolling':lags+rolling,'RF lag+calendar':lags+cal,'RF lag+STL':lags+stl,'E2 – RF đầy đủ':allcols,'RF full−rolling':[c for c in allcols if c not in rolling],'RF full−calendar':[c for c in allcols if c not in cal],'RF full−STL':[c for c in allcols if c not in stl]}
        predictions=pd.DataFrame({'E0 – ngày gần nhất':evaluate.lag_1},index=evaluate.index)
        for name,cols in groups.items():
            model=RandomForestRegressor(n_estimators=trees,min_samples_leaf=5,random_state=42,n_jobs=1).fit(fit[cols],fit.target)
            predictions[name]=model.predict(evaluate[cols])
        key=f'{int(fraction*100)}/{int((end-fraction)*100+.01)}'
        for name,pred in predictions.items():rows.append({'Window':key,'Model':name,'Lag':lag,'Train days':len(fit),'Test days':len(evaluate),'Start':evaluate.index.min(),'End':evaluate.index.max(),'MAE':mean_absolute_error(evaluate.target,pred),'RMSE':root_mean_squared_error(evaluate.target,pred)})
        runs[fraction]={'predictions':predictions,'target':evaluate.target,'features':features,'dataset':data,'train':fit,'test':evaluate,'groups':groups,'lag':lag,'pacf_ci':ci}
    return {'metrics':pd.DataFrame(rows),'runs':runs}


def unit_root_result(series,trend='c'):
    x=np.asarray(series,dtype=float)
    if len(x)<10 or not np.isfinite(x).all() or np.ptp(x)==0:raise ValueError('Unit-root diagnostics need finite nonconstant data')
    a=adfuller(x,regression=trend,autolag='AIC',result_object=False)
    with warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter('always');k=kpss(x,regression=trend,nlags='auto')
    pp=PhillipsPerron(x,trend=trend)
    return {'ADF p':a[1],'ADF lag':a[2],'KPSS p':k[1],'KPSS lag':k[2],'KPSS boundary':bool(seen),'PP p':pp.pvalue,'PP bandwidth':pp.lags,'stationary':a[1]<.05 and k[1]>=.05 and pp.pvalue<.05}


def var_fit_input(frame,lag,maximum=28):return frame.iloc[maximum-lag:]


def granger_specification_grid(daily_pair):
    require_daily(daily_pair)
    if daily_pair.shape[1]!=2:raise ValueError('Exactly two variables required')
    columns=list(daily_pair);index=daily_pair.index[1:]
    transforms={'daily':daily_pair.loc[index],'daily difference':daily_pair.diff().loc[index]}
    specs=[];directions=[];stationarity=[]
    for transform,trend,lag in product(transforms,('c','ct'),(6,14,21,28)):
        z=transforms[transform];spec_id=f'{transform}/{trend}/{lag}';fit=None;diag=False;error='';white=np.nan;stable=False;roots_ok=False
        spec={'spec':spec_id,'Transform':transform,'Trend':trend,'Lag':lag,'Pair':columns,'Common series start':z.index.min(),'Input start':z.index[28-lag] if len(z)>28-lag else None,'Input end':z.index.max(),'Likelihood start':z.index[28] if len(z)>28 else None,'Likelihood end':z.index.max(),'Nobs':max(0,len(z)-28)}
        try:
            roots=[unit_root_result(z[c],trend) for c in columns]
            roots_ok=all(r['stationary'] for r in roots)
            stationarity.extend({'spec':spec_id,'Variable':c,**r} for c,r in zip(columns,roots))
            if len(z)-28<=33 or len(z)-28<=2*lag+(2 if trend=='ct' else 1):raise ValueError('Insufficient effective observations for fixed diagnostics')
            fit=VAR(var_fit_input(z,lag)).fit(lag,trend=trend)
            assert fit.nobs==len(z)-28
            assert var_fit_input(z,lag).index[lag:].equals(z.index[28:])
            # statsmodels uses a translated linear trend; with an intercept the
            # deterministic column space on common response dates is identical.
            if trend=='ct':
                intercept, fitted_trend = fit.endog_lagged[:, :2].T
                dates = z.index[28:]
                np.testing.assert_array_equal(intercept, np.ones(len(dates)))
                np.testing.assert_array_equal(fitted_trend - fitted_trend[0], (dates - dates[0]).days)
            stable=fit.is_stable();spec['BIC']=fit.bic
            white=fit.test_whiteness(nlags=33,adjusted=True).pvalue
            diag=roots_ok and stable and np.isfinite(white) and white>=.05
        except (ValueError,np.linalg.LinAlgError,AssertionError,IndexError,ZeroDivisionError) as exc:error=f'{type(exc).__name__}: {exc}'
        spec.update(stationary=roots_ok,stable=stable,whiteness_p=white,diagnostics_pass=diag,status='ok' if not error else 'error',error=error);specs.append(spec)
        for cause,effect in (columns,columns[::-1]):
            raw=np.nan;status='ok';direction_error=error
            try:
                if fit is None:raise ValueError(error or 'Fit unavailable')
                raw=fit.test_causality(caused=effect,causing=cause,kind='f').pvalue
                if not np.isfinite(raw):raise ValueError('Nonfinite p')
            except (ValueError,np.linalg.LinAlgError,ZeroDivisionError) as exc:status='error';direction_error=f'{type(exc).__name__}: {exc}'
            directions.append({**spec,'Cause':cause,'Effect':effect,'direction_status':status,'direction_error':direction_error,'raw_p':raw,'p_for_BH':float(raw) if status=='ok' else 1.})
    table=pd.DataFrame(directions);table['p_BH']=multipletests(table.p_for_BH,alpha=.05,method='fdr_bh')[1]
    table['interpret']=table.diagnostics_pass & table.status.eq('ok') & table.direction_status.eq('ok') & table.p_BH.le(.05)
    assert len(table)==32
    return {'specifications':pd.DataFrame(specs),'directions':table,'summary':summarize_granger_directions(table),'stationarity':pd.DataFrame(stationarity)}


def summarize_granger_directions(table):
    """Summarize sensitivity by direction and transformation, retaining denominators."""
    transforms=('daily','daily difference')
    summary=[]
    for (cause,effect),group in table.groupby(['Cause','Effect'],sort=False):
        row={'Cause':cause,'Effect':effect,'Diagnosed':int(group.diagnostics_pass.sum()),'Supported':int(group.interpret.sum()),'Denominator':16,'Specifications':group.loc[group.interpret,'spec'].tolist()}
        for transform,sub in group.groupby('Transform',sort=False):
            row[transform+' D/8']=int(sub.diagnostics_pass.sum());row[transform+' S/8']=int(sub.interpret.sum())
        row['Graph label']=f"D={row['Diagnosed']}/16; S={row['Supported']}/16\n"+'; '.join(f"{t}: D={row[t+' D/8']}/8, S={row[t+' S/8']}/8" for t in transforms)
        summary.append(row)
    return pd.DataFrame(summary)
