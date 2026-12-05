import unittest
import numpy as np
import pandas as pd


class TemporalReviewTests(unittest.TestCase):
    def test_complete_masked_interval_still_runs_calendar_ljungbox(self):
        from unittest.mock import patch
        from individualproject.time_series import evaluation
        series=pd.Series(np.random.default_rng(42).poisson(12,1630).astype(float),index=pd.date_range('2020-01-01',periods=1630))
        with patch.object(evaluation,'calendar_ljungbox',wraps=evaluation.calendar_ljungbox) as lb:
            rows=evaluation.imputation_sensitivity(series,seeds=())['metrics']
        self.assertTrue(rows.Masked.eq(82).all())
        self.assertTrue(rows.Common.eq(82).all())
        self.assertTrue(rows['LB status'].eq('ok').all())
        self.assertTrue(np.isfinite(rows['Ljung-Box p']).all())
        self.assertEqual(lb.call_count,len(rows))

    def test_calendar_ljungbox_requires_the_entire_masked_interval(self):
        from unittest.mock import patch
        from individualproject.time_series import evaluation
        series=pd.Series(np.random.default_rng(42).poisson(12,1630).astype(float),index=pd.date_range('2020-01-01',periods=1630))
        original=evaluation.impute_all
        for endpoint in (0,-1):
            with self.subTest(missing_endpoint=endpoint):
                def incomplete_fill(masked):
                    filled=original(masked)
                    missing=np.flatnonzero(masked.isna())
                    if np.all(np.diff(missing)==1):
                        filled.loc[masked.index[missing[endpoint]],'Linear']=np.nan
                    return filled
                with patch.object(evaluation,'impute_all',side_effect=incomplete_fill),patch.object(evaluation,'calendar_ljungbox',wraps=evaluation.calendar_ljungbox) as lb:
                    result=evaluation.imputation_sensitivity(series,seeds=(42,))
                rows=result['metrics'].query("Design == 'Contiguous'")
                self.assertTrue(rows.Masked.eq(82).all())
                self.assertTrue(rows.Common.eq(81).all())
                self.assertFalse(rows['LB status'].eq('ok').any())
                self.assertTrue(rows['Ljung-Box p'].isna().all())
                self.assertTrue(rows['Ljung-Box Q'].isna().all())
                lb.assert_not_called()

    def test_target_selection_is_invariant_to_future_values(self):
        from individualproject.time_series.evaluation import select_target_prefix
        rng=np.random.default_rng(12);n=240
        frame=pd.DataFrame({'new_target':np.arange(n)%7+np.arange(n)/20,'other':rng.uniform(1,9,n)},index=pd.date_range('2020-01-01',periods=n))
        initial=select_target_prefix(frame,list(frame),raw_differences=frame)
        for val in [np.nan,1e9,0]:
            changed=frame.copy();changed.iloc[int(.6*n):]=val
            got=select_target_prefix(changed,list(frame),raw_differences=changed)
            self.assertEqual(initial['candidates'],got['candidates']);self.assertEqual(initial['target'],got['target'])
        self.assertIn(initial['target'],frame)

    def test_contiguous_mask_and_calendar_errors(self):
        from individualproject.time_series.evaluation import contiguous_mask, calendar_ljungbox
        series=pd.Series(np.arange(300.),index=pd.date_range('2020-01-01',periods=300))
        mask=contiguous_mask(series)
        pos=np.flatnonzero(mask)
        self.assertTrue(np.all(np.diff(pos)==1));self.assertGreater(pos[0],0);self.assertLess(pos[-1],299)
        with self.assertRaises(ValueError):calendar_ljungbox(series.iloc[[1,3,4,5]],lag=2)

    def test_common_var_dates_and_grid_error_rows(self):
        from individualproject.time_series.evaluation import var_fit_input, granger_specification_grid
        frame=pd.DataFrame(np.random.default_rng(42).normal(size=(180,2)),columns=['x','y'],index=pd.date_range('2020-01-01',periods=180))
        for lag in [6,28]:self.assertTrue(var_fit_input(frame,lag).index[lag:].equals(frame.index[28:]))
        specs = granger_specification_grid(frame)['specifications']
        trend_specs = specs[specs.Trend.eq('ct')]
        self.assertEqual(len(trend_specs), 8)
        self.assertTrue(trend_specs.status.eq('ok').all(), trend_specs.error.tolist())
        result=granger_specification_grid(frame.iloc[:35])
        self.assertEqual(len(result['directions']),32)
        self.assertFalse(result['directions']['interpret'].any())

    def test_empty_jaccard(self):
        from individualproject.time_series.evaluation import flag_agreement
        r=flag_agreement(pd.Series(False,index=range(4)),pd.Series(False,index=range(4)))
        self.assertTrue(r['both_empty']);self.assertTrue(np.isnan(r['Jaccard']))

    def test_expanding_forecasts_share_dates_and_keep_persistence(self):
        from individualproject.time_series.evaluation import forecast_ablation
        rng=np.random.default_rng(43)
        series=pd.Series(rng.poisson(10,240).astype(float),index=pd.date_range('2021-01-01',periods=240))
        result=forecast_ablation(series,trees=3)
        self.assertEqual(set(result['runs']),{.6,.7,.8})
        for fraction,run in result['runs'].items():
            self.assertIn('E0 – ngày gần nhất',run['predictions'])
            self.assertTrue(run['predictions'].index.equals(run['target'].index))
            self.assertFalse(run['predictions'].isna().any().any())
            self.assertLess(run['train'].index.max(),run['test'].index.min())
        self.assertEqual(len(result['metrics']),27)

    def test_granger_counts_distinguish_one_and_twelve_specs(self):
        from individualproject.time_series import evaluation
        self.assertTrue(hasattr(evaluation,'summarize_granger_directions'))
        rows=[]
        for i in range(16):
            rows.append({'Cause':'x','Effect':'y','Transform':'daily' if i<8 else 'daily difference','spec':str(i),'diagnostics_pass':True,'interpret':i<1})
        one=evaluation.summarize_granger_directions(pd.DataFrame(rows)).iloc[0]
        for i in range(16):rows[i]['interpret']=i<12
        twelve=evaluation.summarize_granger_directions(pd.DataFrame(rows)).iloc[0]
        self.assertEqual(one.Supported,1);self.assertEqual(twelve.Supported,12)
        self.assertIn('S=1/16',one['Graph label']);self.assertIn('S=12/16',twelve['Graph label'])
        self.assertEqual(one['daily S/8'],1)
        self.assertEqual(twelve['daily difference S/8'],4)
