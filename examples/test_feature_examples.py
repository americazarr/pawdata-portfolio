import json
import unittest
import feature_examples as ex

class FeatureExamplesTests(unittest.TestCase):
    def setUp(self):
        self.db = ex.sample_db()

    def tearDown(self):
        self.db.close()

    def check(self, response, status):
        self.assertEqual(response["statusCode"], status)
        return json.loads(response["body"])

    def test_accounts(self):
        new = self.check(ex.register_sample_profile(self.db, "Demo Owner"), 201)
        self.assertEqual(self.check(ex.retrieve_sample_profile(self.db, new["id"]), 200)["name"], "Demo Owner")
        self.check(ex.register_sample_profile(self.db, " "), 400)

    def test_pets(self):
        self.assertEqual(self.check(ex.retrieve_sample_pet(self.db, 1), 200)["name"], "Maple")
        self.assertIn("Dog", self.check(ex.species_and_breeds(), 200))
        self.check(ex.retrieve_sample_pet(self.db, 99), 404)

    def test_health_records(self):
        new = self.check(ex.create_sample_record(self.db, 1, "Sample visit"), 201)
        self.assertEqual(self.check(ex.retrieve_sample_record(self.db, new["id"]), 200)["note"], "Sample visit")
        self.check(ex.create_sample_record(self.db, 99, "Sample visit"), 404)

    def test_community(self):
        self.assertTrue(self.check(ex.list_sample_events(), 200))
        self.check(ex.save_sample_message(self.db, "Hello"), 201)
        self.check(ex.save_sample_message(self.db, ""), 400)

    def test_notifications(self):
        new = self.check(ex.create_sample_reminder(self.db, "Sample reminder"), 201)
        self.assertEqual(self.check(ex.retrieve_sample_reminder(self.db, new["id"]), 200)["text"], "Sample reminder")
        self.check(ex.retrieve_sample_reminder(self.db, False), 400)

    def test_contact_app_data(self):
        self.assertIn("Feedback", self.check(ex.contact_categories(), 200))
        self.assertIn("Pets", self.check(ex.sample_app_data(), 200)["features"])

    def test_generic_error(self):
        self.db.close()
        self.assertEqual(self.check(ex.retrieve_sample_pet(self.db, 1), 500), {"error": "Unable to read sample data"})

if __name__ == "__main__":
    unittest.main()
