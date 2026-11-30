"""AI-assisted offline portfolio demonstration; not original PawData deployment code."""
import json
import logging
import os
import sqlite3

LOG = logging.getLogger(__name__)

def response(status, payload):
    return {"statusCode": status, "headers": {"Content-Type": "application/json"},
            "body": json.dumps(payload)}

def sample_database():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE pets (id INTEGER PRIMARY KEY, name TEXT, species TEXT)")
    db.executemany("INSERT INTO pets VALUES (?, ?, ?)",
                   [(1, "Maple", "Dog"), (2, "Clover", "Cat")])
    return db

def get_pet(event, db):
    """Read fictional records. No network or real account data involved."""
    raw = event.get("pet_id")
    if type(raw) is not int or raw <= 0:
        return response(400, {"error": "A positive integer pet ID is required."})
    try:
        row = db.execute("SELECT id, name, species FROM pets WHERE id = ?", (raw,)).fetchone()
        if row is None:
            return response(404, {"error": "Record not found."})
        return response(200, dict(zip(("id", "name", "species"), row)))
    except sqlite3.Error:
        LOG.error("Demo database operation failed.")
        return response(500, {"error": "Unable to retrieve record."})

def demo():
    # Configuration example: non-sensitive label, not a database credential.
    print(os.getenv("DEMO_LABEL", "PawData offline demo"))
    with sample_database() as db:
        print(get_pet({"pet_id": 1}, db)["body"])

if __name__ == "__main__":
    demo()
