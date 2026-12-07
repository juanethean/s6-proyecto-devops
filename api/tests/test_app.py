import unittest
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from app import app


class ApiTestCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "healthy")

    def test_documentos_endpoint(self):
        response = self.client.get("/api/documentos")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("documentos", data)
        self.assertGreaterEqual(data["total"], 1)


if __name__ == "__main__":
    unittest.main()