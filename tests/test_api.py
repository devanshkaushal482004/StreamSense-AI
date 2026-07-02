import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

class TestAPI(unittest.TestCase):
    
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_predict_endpoint_all(self):
        # Test for all countries
        response = self.app.get('/predict?country=all&views=100&duration=45')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['country'], 'all')
        self.assertIn('prediction', data)
        self.assertIn('time_ms', data)

    def test_predict_endpoint_specific(self):
        # Test for specific country
        response = self.app.get('/predict?country=uk&views=100&duration=45')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['country'], 'uk')
        self.assertIn('prediction', data)

    def test_predict_endpoint_invalid_args(self):
        # Test with invalid views
        response = self.app.get('/predict?country=us&views=abc')
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
