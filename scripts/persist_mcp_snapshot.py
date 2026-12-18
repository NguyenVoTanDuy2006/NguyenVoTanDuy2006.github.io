"""Persist real MCP notebook snapshots, preserving source and execution evidence.

MCP exports display MIME items separately. Adjacent distinct display MIME types
are recombined into bundles; stream/error boundaries and repeated MIME types
start new outputs. No execution counts or measurements are synthesized.
"""
import argparse
import json
from pathlib import Path
import nbformat


def outputs_from_snapshot(items):
    result=[];data={}
    def flush():
        nonlocal data
        if data:result.append(nbformat.v4.new_output('display_data',data=data,metadata={}));data={}
    for item in items:
        if item.get('truncated') or item.get('omitted'):raise ValueError('Incomplete MCP output export')
        kind=item['kind'];mime=item.get('mime')
        if kind in ('stdout','stderr'):
            flush();result.append(nbformat.v4.new_output('stream',name=kind,text=item.get('text','')))
        elif kind=='error':
            flush();result.append(nbformat.v4.new_output('error',ename=item.get('ename','Error'),evalue=item.get('evalue',''),traceback=item.get('traceback',[])))
        else:
            if mime is None:raise ValueError('MCP output missing MIME type')
            if mime in data:flush()
            if kind=='image':value=item['base64']
            elif kind=='html':value=item.get('html',item.get('text',''))
            elif kind=='json':value=item.get('json')
            else:value=item.get('text','')
            data[mime]=value
    flush();return result


def persist(snapshot_path,notebook_path):
    snapshot=json.loads(Path(snapshot_path).read_text());original=nbformat.read(notebook_path,as_version=4)
    old={c.id:c for c in original.cells};cells=[]
    for c in snapshot['cells']:
        id=c['cell_id'];source=c['source']
        if c['kind']=='code':
            cell=nbformat.v4.new_code_cell(source,id=id)
            execution=c.get('execution') or {}
            if execution.get('status') not in ('succeeded','failed'):
                raise ValueError('Incomplete execution: '+id)
            cell.execution_count=execution['execution_order']
            cell.outputs=outputs_from_snapshot(c.get('outputs',[]))
            cell.metadata=(old[id].metadata.copy() if id in old else {})
            cell.metadata['mcp_execution']={k:execution.get(k) for k in ['status','started_at','ended_at','execution_order']}
        else:cell=nbformat.v4.new_markdown_cell(source,id=id,metadata=old[id].metadata.copy() if id in old else {})
        cells.append(cell)
    original.cells=cells
    original.metadata['review_revision']={'design':'2026-12-05-experiment-review-fixes','status':'executed via MCP','snapshot_notebook_version':snapshot['notebook']['notebook_version'],'kernel_generation':snapshot['notebook'].get('kernel',{}).get('generation')}
    nbformat.validate(original);nbformat.write(original,notebook_path)
    print('Persisted real MCP outputs:',notebook_path,'code cells:',sum(c.cell_type=='code' for c in cells))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('snapshot');p.add_argument('notebook');a=p.parse_args();persist(a.snapshot,a.notebook)
