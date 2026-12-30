import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest
from metrics import evaluate

class Smoke(unittest.TestCase):
    def test_synthetic_evaluation(self):
        rows=evaluate()
        self.assertEqual(len(rows),40)
        self.assertTrue(rows.event.str.startswith('Sim-').all())
        self.assertTrue(rows.prediction_ape.notna().all())
        self.assertTrue(rows.baseline_ape.notna().all())
    def test_ui_and_filter(self):
        app=AppTest.from_file(str(Path(__file__).parent.parent/'app.py')).run(timeout=30)
        self.assertFalse(app.exception)
        self.assertIn('SYNTHETIC DEMO',app.info[0].value)
        self.assertEqual(app.metric[0].value,'40')
        app.selectbox[0].select(3).run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].value,'20')

if __name__=='__main__': unittest.main()
