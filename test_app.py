import unittest
from app.app import app

class FlaskTestCase(unittest.TestCase):
    def test_predict(self):
        tester = app.test_client(self)
        response = tester.post('/predict', json={"features": [100, 200, 300]})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
