"""Record source and artifact hashes; this script does not execute notebooks."""
import argparse
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
NOTEBOOKS=('book/text/text_preprocessing.ipynb','book/time_series/temporal.ipynb')


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def source_hash(notebook):
    cells=[{'id':c['id'],'source':''.join(c['source']) if isinstance(c['source'],list) else c['source']} for c in notebook['cells'] if c['cell_type']=='code']
    return hashlib.sha256(json.dumps(cells,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def audit():
    notebooks={}
    for name in NOTEBOOKS:
        p=ROOT/name;n=json.loads(p.read_text());cells=[c for c in n['cells'] if c['cell_type']=='code']
        notebooks[name]={'file_sha256':digest(p),'code_source_sha256':source_hash(n),'code_cells':len(cells),'execution_counts':[c.get('execution_count') for c in cells],'error_outputs':sum(o.get('output_type')=='error' for c in cells for o in c.get('outputs',[]))}
    dependencies=[*sorted((ROOT/'src').rglob('*.py')),ROOT/'uv.lock',ROOT/'scripts/nltk_resources.sha256']
    raw=[*sorted((ROOT/'data/raw/ukraine_war').glob('*.csv')),*sorted((ROOT/'data/raw/stack_overflow_60k').glob('*.csv'))]
    return {'checked_at_utc':datetime.now(timezone.utc).isoformat(),'mode':'static_review','notebooks_executed':False,'notebooks':notebooks,'modules_and_lock':{str(p.relative_to(ROOT)):digest(p) for p in dependencies},'data':{str(p.relative_to(ROOT)):digest(p) for p in raw}}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True);parser.add_argument('--compare',type=Path)
    args=parser.parse_args();result=audit()
    if args.compare:
        baseline=json.loads(args.compare.read_text());mismatches=[]
        for name,item in result['notebooks'].items():
            if item['code_source_sha256']!=baseline['notebooks'][name]['code_source_sha256']:mismatches.append(name+' code')
        for name,sha in baseline['modules_and_lock'].items():
            if result['modules_and_lock'].get(name)!=sha:mismatches.append(name)
        if result['data']!=baseline['data']:mismatches.append('raw datasets')
        result['comparison']={'baseline':str(args.compare),'source_and_dependencies_match':not mismatches,'mismatches':mismatches}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    try:
        with args.output.open('x') as stream:
            stream.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    except FileExistsError:
        parser.error('Refusing to overwrite existing audit: '+str(args.output)+'. Choose a new --output path.')
    print('Static audit written:',args.output)
    if result.get('comparison',{}).get('mismatches'):raise SystemExit(1)

if __name__=='__main__':main()
