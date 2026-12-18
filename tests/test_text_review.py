import unittest
import numpy as np
from pathlib import Path
import nltk
nltk.data.path.insert(0,str(Path(__file__).resolve().parents[1]/"data/interim/nltk_data"))
from individualproject.text import preprocessing as p


class TextReviewTests(unittest.TestCase):
    def test_geometry_uses_all_rows_when_sample_exhausts_common_pool(self):
        from individualproject.text.evaluation import geometry_sensitivity
        labels = np.repeat(np.arange(3), 4)
        vectors = np.eye(3)[labels]
        result = geometry_sensitivity({'example': vectors}, labels, np.arange(12), size=12)
        for ids in result['sample_ids'].values():
            self.assertEqual(ids, list(range(12)))

    def test_ablation_rebuilds_all_inputs_after_an_interrupted_run(self):
        import contextlib
        import copy
        import io
        import json
        import pandas as pd
        from unittest.mock import patch
        from individualproject.text import evaluation

        notebook=json.loads((Path(__file__).resolve().parents[1]/'book/text/text_preprocessing.ipynb').read_text())
        source=''.join(next(c['source'] for c in notebook['cells'] if c['id']=='normalization-controlled-ablation'))
        train=pd.DataFrame({'Title':['Example'],'Body':['<p>Keep @Override 123. Current!</p>']})
        parsed=[p.parse_body(train.Body.iloc[0])]
        full=[list(p.protected_full_stages(train.Title.iloc[0],train.Body.iloc[0],parsed[0]))[-1]]
        minimal=['CURRENT N0'];legacy=['CURRENT LEGACY']
        texts={'N0':(minimal,[]),'N1 legacy':(legacy,[]),'N1 protected':(full,[])}
        stale={'N1 full':full,'N0 control':['STALE N0'],'N1 legacy control':['STALE LEGACY'],**{'Without '+step:['STALE '+step] for step in p.PROTECTED_STEPS}}
        scored=[]
        def score(estimator,documents):
            scored.append(copy.deepcopy(documents))
            return {'Macro F1':0.5}
        env={'train':train,'parsed_train':parsed,'full_train':full,'minimal_train':minimal,'legacy_train':legacy,
             'ablation_documents':stale,'PROTECTED_STEPS':p.PROTECTED_STEPS,'protected_full_stages':p.protected_full_stages,
             'texts':texts,'word_corpora':{k:([p.protected_word_tokens(s) for s in pair[0]],[]) for k,pair in texts.items()},
             'word_tokens':p.protected_word_tokens,'transform_tokens':evaluation.transform_tokens,
             'selected_normalization':'N0','selected_stop':'S0','selected_morph':'M0 None','tfidf_order':2,
             'score_pipeline':score,'make_pipeline':lambda *args:None,'tfidf':lambda order:None,'svm':lambda:None,
             'display':lambda *args:None,'pd':pd}
        with patch('importlib.reload',return_value=evaluation),contextlib.redirect_stdout(io.StringIO()):
            exec(compile(source,'ablation-cell','exec'),env)
        expected=[full,minimal,legacy]+[[list(p.protected_full_stages(train.Title.iloc[0],train.Body.iloc[0],parsed[0],skip_steps=(step,)))[-1]] for step in p.PROTECTED_STEPS]
        self.assertEqual(scored,[[p.protected_word_tokens(s) for s in row] for row in expected])
        self.assertEqual(env['ablation_scores'].loc['N1 full','Delta vs full N1'],0)

    def test_technical_units_survive_raw_and_html(self):
        self.assertTrue(hasattr(p, 'protected_full_stages'))
        for body in ['@Override #import @angular/core .NET ASP.NET C++17 C# v4.8 /tmp/a.py',
                     '<p><code>@Override #import C++17</code></p>']:
            result = list(p.protected_full_stages('', body, p.parse_body(body)))[-1]
            for token in ['@override', '#import', 'c++17']:
                self.assertIn(token, p.protected_word_tokens(result))
        for token in ['@angular/core', '.net', 'asp.net', 'c#', 'v4.8', '/tmp/a.py']:
            self.assertIn(token, p.protected_word_tokens(list(p.protected_full_stages('', '@Override #import @angular/core .NET ASP.NET C++17 C# v4.8 /tmp/a.py',p.parse_body('@Override #import @angular/core .NET ASP.NET C++17 C# v4.8 /tmp/a.py')))[-1]))

    def test_nested_predictions_cover_once_and_exclude_outer_eval(self):
        from individualproject.text.evaluation import nested_text_cv
        y=np.array(['a','b','c']*30)
        docs=[[f'class{x}',f'item{i%5}'] for i,x in enumerate(y)]
        corpora={k:docs for k in ['N0','N1 legacy','N1 protected']}
        result=nested_text_cv(corpora,y,np.arange(len(y)))
        self.assertEqual(len(result['oof']),len(y))
        self.assertEqual(result['oof']['position'].nunique(),len(y))
        for evidence in result['evidence']:
            outside=set(evidence['outer_eval'])
            self.assertFalse(outside & set(evidence['inner_fit']))
            self.assertFalse(outside & set(evidence['inner_eval']))
            for fit,evaluate in evidence['morph_folds']:
                self.assertFalse(outside & (set(fit)|set(evaluate)))
        with self.assertRaises(ValueError):nested_text_cv(corpora,y,np.arange(len(y)),n_jobs=2)

    def test_sentence_oov_counts_occurrences(self):
        from individualproject.text.evaluation import sentence_branch_metrics
        r=sentence_branch_metrics(['Known.'],['Unknown. Unknown.','Known.'],lambda x:x.split())
        self.assertEqual(r['oov_occurrences'],2)
        self.assertEqual(r['eval_sentences'],3)
        self.assertAlmostEqual(r['oov_rate'],2/3)
        self.assertTrue(np.isnan(sentence_branch_metrics([''],[''],lambda x:[])['oov_rate']))

    def test_selection_ignores_disallowed_labels_and_vocabulary(self):
        from individualproject.text.evaluation import select_text_configuration
        y=np.array(['a','b','c']*30);allowed=np.arange(75)
        docs=[[f'class{x}',f'item{i%5}'] for i,x in enumerate(y)]
        corpora={k:docs for k in ['N0','N1 legacy','N1 protected']}
        initial=select_text_configuration(corpora,y,allowed)
        changed={k:[list(d) for d in docs] for k in corpora};changed_y=y.copy()
        for k in changed:
            for i in range(75,90):changed[k][i]=['onlyoutside','NEWTOKEN']
        changed_y[75:]=np.roll(changed_y[75:],1)
        after=select_text_configuration(changed,changed_y,allowed)
        self.assertEqual(initial['config'],after['config'])
        import pandas as pd
        for key in ['normalization','stop_scores','morph_scores','ngram_scores']:
            pd.testing.assert_frame_equal(initial['evidence'][key],after['evidence'][key])

    def test_protection_ablation_and_punctuation_only(self):
        from individualproject.text.preprocessing import protected_full_stages,parse_body
        body='@Override #import Keep this. Another sentence! Why? v4.8'
        full=list(protected_full_stages('',body,parse_body(body)))[-1]
        dropped=list(protected_full_stages('',body,parse_body(body),skip_steps=('protect_technical',)))[-1]
        self.assertIn('@override',full);self.assertNotIn('@override',dropped)
        kept=list(protected_full_stages('',body,parse_body(body),keep_sentence_punctuation=True))[-1]
        self.assertEqual(full,kept.replace('this.','this ').replace('sentence!','sentence ').replace('why?','why ').replace('  ',' ').strip())

    def test_normalization_audit_keeps_lowercase_and_html_separate(self):
        title='Title';body='<p>HELLO @Override</p>';parsed=p.parse_body(body)
        stages=list(p.protected_full_stages(title,body,parsed))
        self.assertEqual(len(stages),9)
        self.assertEqual(stages[1],p.raw_text(title,body).lower())
        self.assertNotIn('<p>',stages[2])
        self.assertIn('@override',stages[-1])

    def test_reference_cache_reuses_only_exact_input(self):
        from individualproject.text import evaluation
        self.assertTrue(hasattr(evaluation,'tokens_with_reference_cache'))
        calls=[]
        def tokenize(text):calls.append(text);return [text]
        cache={'known':['known'],'':[]}
        rows,hits=evaluation.tokens_with_reference_cache(['known','New','known','','New'],cache,tokenize)
        self.assertEqual(hits,3)
        self.assertEqual(calls,['New','New'])
        self.assertEqual(rows,[['known'],['New'],['known'],[],['New']])
