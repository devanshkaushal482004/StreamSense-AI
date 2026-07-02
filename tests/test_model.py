import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from model import train_models, model_predict, MODEL_DIR

class TestModel(unittest.TestCase):
    
    def test_train_models(self):
        # Train models and verify it returns metrics
        results = train_models()
        self.assertIn('base_rmse', results)
        self.assertIn('rf_rmse', results)
        
        # Verify models are saved
        self.assertTrue(os.path.exists(os.path.join(MODEL_DIR, 'best_model.joblib')))
        self.assertTrue(os.path.exists(os.path.join(MODEL_DIR, 'features.joblib')))
        
    def test_model_predict(self):
        # Test prediction function
        pred = model_predict('uk', 50.0, 30.0)
        self.assertIsInstance(pred, float)

if __name__ == '__main__':
    unittest.main()
