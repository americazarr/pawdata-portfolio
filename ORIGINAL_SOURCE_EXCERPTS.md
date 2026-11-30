# PawData — Original source excerpts

These excerpts are taken from the original Python Lambda functions developed for PawData. They highlight selected portions of the backend implementation, with original statements preserved and indentation normalized for readability. The excerpts are not standalone deployable handlers.

> **Sensitive data and implementation details omitted for public distribution.** Configuration, private endpoints, access-control internals, database connection and query details, and security-sensitive operational logic are not included.

The appDataServerFetch function is intentionally excluded.

## Accounts and profiles

### `PawRegistration`

> Sensitive data and implementation details omitted.

```python
username = str(body.get("username", "")).strip()
# ...
fname = str(body.get("fname", "")).strip()
# ...
lname = str(body.get("lname", "")).strip()
# ...
```

### `PawLogin`

> Sensitive data and implementation details omitted.

```python
if isinstance(body, str):
    body = json.loads(body)
# ...
```

### `Session_Checker_API`

> Sensitive data and implementation details omitted.

```python
if isinstance(body, str) and body.strip():
    try:
        body = json.loads(body)
    except Exception:
        body = {}
elif isinstance(body, dict):
    pass
else:
    body = {}
# ...
```

### `hash_password_for_registration`

> Sensitive data and implementation details omitted.

The archived handler is deprecated; only its generic HTTP status is included.

```python
"statusCode": 410,
# ...
```

### `forgot_password`

Handles the password-recovery request and coordinates delivery of the recovery email. The excerpt shows the completion response.

> Sensitive data and implementation details omitted.

```python
return response(200, {
    "message": "Reset code generated and sent successfully"
})
```

### `reset_pass`

Handles password changes after recovery verification. The excerpt shows the original use of bcrypt to hash the replacement password.

> Sensitive data and implementation details omitted.

```python
hashed_password = bcrypt.hashpw(
    new_password.encode("utf-8"),
    bcrypt.gensalt()
).decode("utf-8")
# ...
return response(200, {"message": "Password reset successfully"})
```

### `retrieve_user_profile`

> Sensitive data and implementation details omitted.

```python
parsed = json.loads(body)
# ...
body = parsed if isinstance(parsed, dict) else {}
# ...
```

### `update_user_profile`

> Sensitive data and implementation details omitted.

```python
new_fname = fname if fname is not None else current_fname
# ...
new_lname = lname if lname is not None else current_lname
# ...
new_profile_photo_url = profile_photo_url if profile_photo_url is not None else current_photo
# ...
```

### `user_profile_photo`

> Sensitive data and implementation details omitted.

```python
content_type = (qs.get("content_type") or "image/jpeg").strip().lower()
# ...
allowed = {"image/jpeg", "image/png"}
# ...
ext = "jpg" if content_type == "image/jpeg" else "png"
# ...
```

### `delete_user`

> Sensitive data and implementation details omitted.

```python
return response(200, {"message": "User account soft deleted successfully"})
# ...
```

## Pets and reference data

### `Pets`

> Sensitive data and implementation details omitted.

```python
pet_name = body.get("pet_name")
# ...
species = body.get("species")
# ...
breed = body.get("breed")
# ...
gender = body.get("gender")
# ...
dob = body.get("dob")
# ...
weight_lb = body.get("weight_lb")
# ...
```

### `pet_photo_upload_url`

> Sensitive data and implementation details omitted.

```python
content_type = str(qs.get("content_type") or "image/jpeg").strip().lower()
# ...
allowed = {"image/jpeg", "image/png"}
# ...
ext = "jpg" if content_type == "image/jpeg" else "png"
# ...
```

### `retrieve_species_breeds`

> Sensitive data and implementation details omitted.

```python
return response(200, [{"species_id": r[0], "species_name": r[1]} for r in rows])
# ...
return response(200, [{"breed_id": r[0], "breed_name": r[1]} for r in rows])
# ...
```

## Health records and photos

### `create_records`

> Sensitive data and implementation details omitted.

```python
missing = [k for k in required if k not in body or body[k] in (None, "")]
# ...
pet_id = body["pet_id"]
# ...
record_type = body["record_type"]
# ...
title = body["title"]
# ...
allowed_record_types = ["medication", "vaccine", "visit", "grooming", "other"]
# ...
record_type = str(record_type).strip().lower()
# ...
description = body.get("description")
# ...
comments = body.get("comments")
# ...
next_due_date = body.get("next_due_date")
# ...
```

### `retrieve_records`

> Sensitive data and implementation details omitted.

```python
allowed_record_types = ["medication", "vaccine", "visit", "grooming", "other"]
# ...
record_type = str(record_type).strip().lower()
# ...
records = []
# ...
item = dict(zip(cols, r))
# ...
```

### `update_records`

> Sensitive data and implementation details omitted.

```python
allowed_record_types = ["medication", "vaccine", "visit", "grooming", "other"]
# ...
record_type = str(body["record_type"]).strip().lower()
# ...
body["record_type"] = record_type
# ...
```

### `delete_records`

> Sensitive data and implementation details omitted.

```python
return response(200, {
    "message": "Record deleted",
    "record_id": deleted[0]
})
# ...
```

### `record_photo_upload_url`

> Sensitive data and implementation details omitted.

```python
content_type = (qs.get("content_type") or "image/jpeg").strip().lower()
# ...
allowed = {
    "image/jpeg": "jpg",
    "image/png": "png",
    "image/webp": "webp"
}
# ...
ext = allowed[content_type]
# ...
```

### `save_record_photo`

> Sensitive data and implementation details omitted.

```python
record_id = body.get("record_id")
# ...
missing = []
# ...
if not record_id:
    missing.append("record_id")
# ...
record_id = int(record_id)
# ...
```

### `retrieve_record_photos`

> Sensitive data and implementation details omitted.

```python
photos = []
# ...
photo_url = row["photo_url"]
# ...
```

### `update_record_photo`

> Sensitive data and implementation details omitted.

```python
updated_photo["created_at"] = str(updated_photo["created_at"]) if updated_photo["created_at"] else None
# ...
```

### `delete_record_photo`

> Sensitive data and implementation details omitted.

```python
record_id = int(record_id)
# ...
photo_id = int(photo_id)
# ...
```

## Community

### `retrieve_chatrooms`

> Sensitive data and implementation details omitted.

```python
if isinstance(body, str) and body.strip() != "":
    try:
        body = json.loads(body)
    except Exception:
        body = {}
elif isinstance(body, dict):
    pass
else:
    body = {}
# ...
```

### `retrieve_events`

> Sensitive data and implementation details omitted.

```python
if isinstance(body, str) and body.strip() != "":
    try:
        body = json.loads(body)
    except Exception:
        body = {}
elif isinstance(body, dict):
    pass
else:
    body = {}
# ...
events_list = []
# ...
```

### `retrieve_messages`

> Sensitive data and implementation details omitted.

```python
messages_list = []
# ...
return response(200, {"valid": True, "messages": messages_list})
# ...
```

### `send_message`

> Sensitive data and implementation details omitted.

```python
chatroom_id = int(str(body["chatroom_id"]).strip())
# ...
text = str(body["text"]).strip()
# ...
```

## Notifications

### `create_notifications`

> Sensitive data and implementation details omitted.

```python
today = datetime.now().date()
# ...
created = 0
# ...
skipped_duplicates = 0
# ...
if remind_days_before is None:
    continue
# ...
notify_date = next_due_date - timedelta(days=remind_days_before)
# ...
notif_type = "due_soon"
# ...
if exists:
    skipped_duplicates += 1
    continue
# ...
```

### `retrieve_notifications`

> Sensitive data and implementation details omitted.

```python
return response(200, {"notifications": notifications})
# ...
```

### `mark_notification_as_read`

> Sensitive data and implementation details omitted.

```python
notification_id = body.get("notification_id")
# ...
notification_id = int(str(notification_id).strip())
# ...
```

### `unread_notifications`

> Sensitive data and implementation details omitted.

```python
unread_count = result[0] if result else 0
# ...
```

## Contact and application data

### `contact_us`

> Sensitive data and implementation details omitted.

```python
full_name = body.get("full_name")
# ...
category = body.get("category")
# ...
message = body.get("message")
# ...
allowed_categories = [
    "General Inquiry",
    "Technical Support",
    "Billing",
    "Pet Care Question",
    "Other"
]
# ...
```

### `contact_us_categories`

> Sensitive data and implementation details omitted.

```python
categories = [
    "General Inquiry",
    "Technical Support",
    "Billing",
    "Pet Care Question",
    "Other"
]
# ...
```

[Back to project overview](README.md)
