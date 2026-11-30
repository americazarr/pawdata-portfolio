"""AI-assisted offline examples of PawData feature areas; not deployed code."""
import json
import sqlite3
from contextlib import closing

def result(status, data):
    return {"statusCode": status, "body": json.dumps(data)}

def valid_id(value):
    return type(value) is int and value > 0

def valid_text(value, limit=120):
    return isinstance(value, str) and 0 < len(value.strip()) <= limit

def sample_db():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE profiles (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
        CREATE TABLE pets (id INTEGER PRIMARY KEY, name TEXT, species TEXT);
        CREATE TABLE records (id INTEGER PRIMARY KEY, pet_id INTEGER, note TEXT);
        CREATE TABLE messages (id INTEGER PRIMARY KEY, text TEXT);
        CREATE TABLE reminders (id INTEGER PRIMARY KEY, text TEXT);
        INSERT INTO profiles VALUES (1, 'Sample Owner');
        INSERT INTO pets VALUES (1, 'Maple', 'Dog');
        INSERT INTO records VALUES (1, 1, 'Routine checkup');
    """)
    return db

def lookup(db, sql, key, labels):
    if not valid_id(key):
        return result(400, {"error": "Invalid ID"})
    try:
        row = db.execute(sql, (key,)).fetchone()
        return result(200, dict(zip(labels, row))) if row else result(404, {"error": "Not found"})
    except sqlite3.Error:
        return result(500, {"error": "Unable to read sample data"})

def insert_text(db, sql, text):
    if not valid_text(text):
        return result(400, {"error": "Invalid text"})
    try:
        with db:
            cursor = db.execute(sql, (text.strip(),))
        return result(201, {"id": cursor.lastrowid})
    except sqlite3.Error:
        return result(500, {"error": "Unable to save sample data"})

# 1. Accounts and profiles: fictional profile creation, not authentication.
def register_sample_profile(db, name):
    return insert_text(db, "INSERT INTO profiles (name) VALUES (?)", name)

def retrieve_sample_profile(db, profile_id):
    return lookup(db, "SELECT id, name FROM profiles WHERE id = ?", profile_id, ("id", "name"))

# 2. Pets and reference data.
def retrieve_sample_pet(db, pet_id):
    return lookup(db, "SELECT id, name, species FROM pets WHERE id = ?", pet_id, ("id", "name", "species"))

def species_and_breeds():
    return result(200, {"Dog": ["Beagle", "Labrador"], "Cat": ["Siamese", "Persian"]})

# 3. Health records.
def create_sample_record(db, pet_id, note):
    if not valid_id(pet_id) or not valid_text(note):
        return result(400, {"error": "Invalid record"})
    try:
        with db:
            if db.execute("SELECT id FROM pets WHERE id = ?", (pet_id,)).fetchone() is None:
                return result(404, {"error": "Not found"})
            cursor = db.execute("INSERT INTO records (pet_id, note) VALUES (?, ?)", (pet_id, note.strip()))
        return result(201, {"id": cursor.lastrowid})
    except sqlite3.Error:
        return result(500, {"error": "Unable to save sample data"})

def retrieve_sample_record(db, record_id):
    return lookup(db, "SELECT id, pet_id, note FROM records WHERE id = ?", record_id, ("id", "pet_id", "note"))

# 4. Community.
def list_sample_events():
    return result(200, [{"title": "Sample pet walk", "location": "Demo park"}])

def save_sample_message(db, text):
    return insert_text(db, "INSERT INTO messages (text) VALUES (?)", text)

# 5. Notifications.
def create_sample_reminder(db, text):
    return insert_text(db, "INSERT INTO reminders (text) VALUES (?)", text)

def retrieve_sample_reminder(db, reminder_id):
    return lookup(db, "SELECT id, text FROM reminders WHERE id = ?", reminder_id, ("id", "text"))

# 6. Contact and application data.
def contact_categories():
    return result(200, ["Feedback", "General question", "Technical support"])

def sample_app_data():
    return result(200, {"name": "PawData offline demonstration", "features": ["Pets", "Records", "Reminders"]})

if __name__ == "__main__":
    with closing(sample_db()) as db:
        print(retrieve_sample_pet(db, 1))
        print(create_sample_record(db, 1, "Sample vaccination"))
