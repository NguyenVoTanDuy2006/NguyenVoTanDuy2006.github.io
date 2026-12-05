import unittest

class AuditTests(unittest.TestCase):
    def test_failed_comparison_is_recorded_at_a_new_path(self):
        import contextlib
        import io
        import json
        from pathlib import Path
        import tempfile
        from unittest.mock import patch
        from scripts import audit_notebooks

        baseline={'notebooks':{'example.ipynb':{'code_source_sha256':'old'}},'modules_and_lock':{},'data':{}}
        current={**baseline,'notebooks':{'example.ipynb':{'code_source_sha256':'changed'}}}
        with tempfile.TemporaryDirectory() as folder:
            manifest=Path(folder)/'manifest.json';manifest.write_text(json.dumps(baseline))
            output=Path(folder)/'new-observation.json'
            with patch.object(audit_notebooks,'audit',return_value=current),patch('sys.argv',['audit_notebooks.py','--compare',str(manifest),'--output',str(output)]),contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as failure:
                    audit_notebooks.main()
            self.assertEqual(failure.exception.code,1)
            self.assertEqual(json.loads(output.read_text())['comparison']['mismatches'],['example.ipynb code'])
            self.assertEqual(json.loads(manifest.read_text()),baseline)

    def test_failed_comparison_cannot_overwrite_existing_evidence(self):
        import contextlib
        import io
        import json
        from pathlib import Path
        import tempfile
        from unittest.mock import patch
        from scripts import audit_notebooks

        baseline={'notebooks':{'example.ipynb':{'code_source_sha256':'old'}},'modules_and_lock':{},'data':{}}
        current={**baseline,'notebooks':{'example.ipynb':{'code_source_sha256':'changed'}}}
        with tempfile.TemporaryDirectory() as folder:
            manifest=Path(folder)/'manifest.json'
            manifest.write_text(json.dumps(baseline))
            evidence=Path(folder)/'after-run-observation.json'
            original=b'{"original_evidence": true}\n'
            evidence.write_bytes(original)
            with patch.object(audit_notebooks,'audit',return_value=current), patch('sys.argv',['audit_notebooks.py','--compare',str(manifest),'--output',str(evidence)]), contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit):
                    audit_notebooks.main()
            self.assertEqual(evidence.read_bytes(),original)
            self.assertEqual(json.loads(manifest.read_text()),baseline)

    def test_source_hash_excludes_outputs_and_includes_order_and_id(self):
        import copy
        from scripts.audit_notebooks import source_hash
        n={'cells':[{'cell_type':'code','id':'a','source':['x=1\n'],'execution_count':None,'outputs':[]},{'cell_type':'code','id':'b','source':['y=2\n'],'execution_count':None,'outputs':[]}]}
        before=source_hash(n);other=copy.deepcopy(n)
        other['cells'][0]['outputs']=[{'text':'result'}];other['cells'][0]['execution_count']=1
        self.assertEqual(before,source_hash(other))
        other['cells'].reverse();self.assertNotEqual(before,source_hash(other))
        other=copy.deepcopy(n);other['cells'][0]['id']='changed';self.assertNotEqual(before,source_hash(other))
        other=copy.deepcopy(n);other['cells'][0]['source']=['x=99\n'];self.assertNotEqual(before,source_hash(other))

    def test_mcp_output_bundle_preserves_html_text_and_streams(self):
        from scripts.persist_mcp_snapshot import outputs_from_snapshot
        items=[{'kind':'stdout','text':'measured\n'}, {'kind':'html','mime':'text/html','html':'<b>1.2</b>'}, {'kind':'text','mime':'text/plain','text':'1.2'}, {'kind':'html','mime':'text/html','html':'<b>2</b>'}, {'kind':'text','mime':'text/plain','text':'2'}]
        result=outputs_from_snapshot(items)
        self.assertEqual(len(result),3)
        self.assertEqual(result[0].text,'measured\n')
        self.assertEqual(result[1].data,{'text/html':'<b>1.2</b>','text/plain':'1.2'})
        with self.assertRaises(ValueError):outputs_from_snapshot([{'kind':'text','mime':'text/plain','text':'cut','truncated':True}])
