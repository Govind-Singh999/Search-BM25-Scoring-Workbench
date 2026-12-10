import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

class Tests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(analyze({'documents': [], 'query': 'x', 'k1': 1.2, 'b': 0.75})['ranked'],[])
    def test_no_match(self):
        self.assertEqual(analyze({'documents': [{'id': 'a', 'text': 'y'}], 'query': 'x', 'k1': 1.2, 'b': 0.75})['ranked'],[{'id': 'a', 'score': 0.0}])
    def test_tie(self):
        self.assertEqual(analyze({'documents': [{'id': 'b', 'text': ''}, {'id': 'a', 'text': ''}], 'query': 'x', 'k1': 1.2, 'b': 0.75})['ranked'],[{'id': 'a', 'score': 0.0}, {'id': 'b', 'score': 0.0}])
    def test_idf(self):
        self.assertEqual(analyze({'documents': [{'id': 'a', 'text': 'x'}], 'query': 'X x', 'k1': 1.2, 'b': 0.75})['ranked'],[{'id': 'a', 'score': 0.2876820725}])
    def test_avg(self):
        self.assertEqual(analyze({'documents': [{'id': 'a', 'text': 'x y'}, {'id': 'b', 'text': ''}], 'query': '', 'k1': 1.2, 'b': 0.75})['average_document_length'],1)
    def test_duplicate(self):
        with self.assertRaises(ValueError): analyze({'documents': [{'id': 'a', 'text': 'x'}, {'id': 'a', 'text': 'x'}], 'query': 'x', 'k1': 1.2, 'b': 0.75})
    def test_bad_b(self):
        with self.assertRaises(ValueError): analyze({'documents': [], 'query': 'x', 'k1': 1.2, 'b': 2})
    def test_bad_query(self):
        with self.assertRaises(ValueError): analyze({'documents': [], 'query': 1, 'k1': 1.2, 'b': 0.75})
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
