import json
import unittest
from app import create_app


class ApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

    def test_health(self):
        res = self.client.get('/health')
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json(), {"status": "ok"})

    def test_get_services(self):
        res = self.client.get('/api/v1/services')
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertIsInstance(data, list)
        self.assertGreaterEqual(len(data), 3)
        self.assertIn("id", data[0])

    def test_create_booking_success(self):
        payload = {
            "service_ids": [1, 3],
            "event_date": "2999-12-24",
            "notes": "Test"
        }
        res = self.client.post('/api/v1/bookings', json=payload)
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertIn("booking_id", data)
        self.assertIn("message", data)

    def test_create_booking_missing_service_ids(self):
        payload = {
            "event_date": "2999-12-24",
        }
        res = self.client.post('/api/v1/bookings', json=payload)
        self.assertEqual(res.status_code, 400)
        data = res.get_json()
        self.assertIn("details", data)
        self.assertIn("service_ids", data["details"])

    def test_create_booking_invalid_date(self):
        payload = {
            "service_ids": [1],
            "event_date": "2025/01/01",
        }
        res = self.client.post('/api/v1/bookings', json=payload)
        self.assertEqual(res.status_code, 400)
        data = res.get_json()
        self.assertIn("details", data)
        self.assertIn("event_date", data["details"])


if __name__ == '__main__':
    unittest.main()


