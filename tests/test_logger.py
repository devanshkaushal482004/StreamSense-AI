import unittest
import os
import sys
import shutil

# Ensure we can import from the parent directory
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from logger import update_train_log, update_predict_log, LOG_DIR

class TestLogger(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        # Isolate read/write tests by using a dummy log file
        cls.train_log = os.path.join(LOG_DIR, 'train-test.log')
        cls.predict_log = os.path.join(LOG_DIR, 'predict.log')
        
    def test_update_train_log(self):
        update_train_log("TestModel", {"rmse": 1.0}, "TEST_STATUS")
        self.assertTrue(os.path.exists(self.train_log))
        with open(self.train_log, 'r') as f:
            content = f.read()
            self.assertIn("TestModel", content)
            self.assertIn("TEST_STATUS", content)
            
    def test_update_predict_log(self):
        update_predict_log("uk", 150.0, 10.5)
        self.assertTrue(os.path.exists(self.predict_log))
        with open(self.predict_log, 'r') as f:
            content = f.read()
            self.assertIn("uk", content)
            self.assertIn("150.0", content)

if __name__ == '__main__':
    unittest.main()
