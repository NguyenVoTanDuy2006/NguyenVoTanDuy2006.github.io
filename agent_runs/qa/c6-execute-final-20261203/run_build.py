import datetime,hashlib,json,os,subprocess,time,re
from pathlib import Path
root=Path('/run/media/fernir/Data/Documents/HCMUS/SEMESTER7/DataMining/IndividualProject');os.chdir(root)
out=root/'agent_runs/qa/c6-execute-final-20261203';out.mkdir(exist_ok=True)
env=os.environ.copy();env.update(PYTHONHASHSEED='42',TEXT_THREADS='2',NLTK_DATA=str(root/'data/interim/nltk_data'),HF_HOME=str(root/'data/interim/huggingface-cold-c2'))
cmd=['uv','run','--locked','jupyter','book','build','--html','--execute','--execute-parallel','1','--strict']
clean=['uv','run','--locked','jupyter','book','clean','--all','--yes']
start=time.time();stats={};logpath=out/'build.log'
with logpath.open('w') as log:
 clean_rc=subprocess.call(clean,env=env,stdout=log,stderr=log)
 if clean_rc:raise SystemExit(clean_rc)
 p=subprocess.Popen(cmd,env=env,stdout=log,stderr=log)
 (out/'live.json').write_text(json.dumps({'runner_pid':os.getpid(),'build_pid':p.pid,'start_epoch':start}))
 while p.poll() is None:
  procs={}
  for d in Path('/proc').iterdir():
   if not d.name.isdigit():continue
   try:
    f=dict(x.split(':',1) for x in (d/'status').read_text().splitlines() if ':' in x);procs[int(d.name)]=(int(f['PPid']),f,d)
   except (OSError,ValueError,KeyError):continue
  descendants={p.pid}
  while True:
   nxt=descendants|{pid for pid,(pp,_,_) in procs.items() if pp in descendants}
   if nxt==descendants:break
   descendants=nxt
  for pid in descendants:
   if pid not in procs:continue
   _,f,d=procs[pid]
   try:command=(d/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace')
   except OSError:command=''
   r=stats.setdefault(str(pid),{'pid':pid,'command':command,'first_seen_s':round(time.time()-start,2),'peak_rss_kib':0,'peak_hwm_kib':0})
   r['last_seen_s']=round(time.time()-start,2)
   for key,dest in [('VmRSS','peak_rss_kib'),('VmHWM','peak_hwm_kib')]:
    r[dest]=max(r[dest],int(f.get(key,'0').split()[0]))
  (out/'resource_samples.json').write_text(json.dumps(list(stats.values()),indent=2))
  time.sleep(2)
text=logpath.read_text();logpath.write_text(re.sub(r'(?i)(token=)[^\s&]+',r'\1[REDACTED]',text))
receipt={'command':cmd,'clean_command':clean,'clean_exit_code':clean_rc,'exit_code':p.returncode,'started_at_utc':datetime.datetime.fromtimestamp(start,datetime.timezone.utc).isoformat(),'elapsed_s':round(time.time()-start,2),'processes':list(stats.values()),'authorization':'User authorized execute Book build','notebook_sha':{str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in [Path('book/time_series/temporal.ipynb'),Path('book/text/text_preprocessing.ipynb')]}}
(out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print('BUILD FINISHED',p.returncode,'seconds',receipt['elapsed_s'],flush=True)
raise SystemExit(p.returncode)
