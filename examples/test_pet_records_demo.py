import json
import unittest
from pet_records_demo import get_pet, sample_database

class DemoTests(unittest.TestCase):
    def setUp(self):
        self.db = sample_database()

    def tearDown(self):
        self.db.close()

    def test_existing_record(self):
        result = get_pet({"pet_id": 1}, self.db)
        self.assertEqual(result["statusCode"], 200)
        self.assertEqual(json.loads(result["body"])["name"], "Maple")

    def test_missing_record(self):
        self.assertEqual(get_pet({"pet_id": 99}, self.db)["statusCode"], 404)

    def test_invalid_input(self):
        for value in (None, True, -1, "1"):
            with self.subTest(value=value):
                self.assertEqual(get_pet({"pet_id": value}, self.db)["statusCode"], 400)

    def test_missing_input(self):
        self.assertEqual(get_pet({}, self.db)["statusCode"], 400)

    def test_generic_database_error(self):
        self.db.close()
        result = get_pet({"pet_id": 1}, self.db)
        self.assertEqual(result["statusCode"], 500)
        self.assertEqual(json.loads(result["body"]), {"error": "Unable to retrieve record."})

if __name__ == "__main__":
    unittest.main()
