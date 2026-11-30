# PawData — My work on the AWS backend

**AWS backend developer and project leader | January–March 2026**

I worked on PawData as part of a four-person development team. We developed an application for pet owners to keep track of their pets' health records, appointments and daily care. Each of us was responsible for a different part of the application. I was responsible for the AWS backend and also led the project.

## What I worked on

We started by discussing the information that each screen would need and defining the fields for the database tables. I then worked on the Lambda functions in Python, connected them to PostgreSQL and created the APIs that my teammates needed to implement their features.

I documented 36 API operations, including the methods and expected data, so that the Android, iOS and web developers could work with the same information. We kept track of their implementation progress and addressed questions and issues as they came up.

## How the backend was organized


![PawData AWS architecture](architecture.svg)

The main AWS services I used were Lambda for the Python functions, API Gateway for the REST APIs, RDS for PostgreSQL, S3 for images and SES for password recovery emails.

## Lambda function map

![PawData Lambda function map](lambda-map.svg)

I grouped the 33 Lambda functions by their responsibilities. The diagram shows the shared AWS services rather than individual function-to-function calls.

## Features I supported

| Area | Functionality |
|---|---|
| Accounts | Registration, login, sessions, password recovery and account deletion |
| Profiles | User information and profile photos |
| Pets | Add, view, update and delete pets; species and breed information |
| Health records | Create, view, update and delete records and manage photos |
| Community | Chatrooms, events, retrieving and sending messages |
| Notifications | Reminders, read status and unread counts |
| Contact | Contact forms and categories |

## What I learned from the project

One of the most challenging parts was making sure changes on the backend did not affect the other three platforms. When integration issues came up, I had to review the Lambda functions, database operations and API responses, then coordinate with my teammates to check the changes.

This project helped me understand not only how to develop a backend, but also how important documentation, testing and communication are when different people are working on the same application.

I kept 33 Lambda deployment packages from the project. The 36 documented operations are not the same as the number of Lambda functions, since a function can handle more than one operation and some media uploads use S3 directly. The APIs were tested during the project. See the [API reference](API_REFERENCE.md) for the original testing results.

## Backend security review

One week before our presentation, backend security changes caused integration issues across the client applications. I reviewed and corrected the Lambda functions, restored API functionality and coordinated with my teammates. See the [backend security and troubleshooting case study](SECURITY_REVIEW.md) for the experience and subsequent portfolio source review.

## Original Lambda source excerpts

The [original source excerpts](ORIGINAL_SOURCE_EXCERPTS.md) show portions of 32 archived Lambda handlers, organized by the same six feature groups as the diagram. Sensitive configuration and security-sensitive implementation sections are omitted. These are original source fragments rather than complete deployable handlers. One archived function is not included.

## Supplemental Python demonstrations

The [offline pet records demo](examples/pet_records_demo.py) is an AI-assisted portfolio exercise using fictional data and an in-memory SQLite database. It illustrates parameterized queries, input validation, JSON responses and privacy-conscious error handling. These supplementary demonstrations are separate from the original project source. The [five unit tests](examples/test_pet_records_demo.py) passed locally.

To run the demo and tests from the repository root:

```sh
cd examples
python pet_records_demo.py
python -m unittest -v
```

### Examples by feature group

The [feature examples](examples/feature_examples.py) contain two illustrative Python operations for each of the six categories in the Lambda diagram. These AI-assisted demonstrations are simplified, offline adaptations of the project features, not the original deployed handlers. They use fictional data only.

| Group | Examples |
|---|---|
| Accounts and profiles | Sample profile creation and retrieval (no real authentication) |
| Pets and reference data | Pet retrieval and species/breed reference data |
| Health records | Record creation and retrieval |
| Community | Sample events and message storage |
| Notifications | Reminder creation and retrieval |
| Contact and application data | Contact categories and sample app metadata |

The [feature test suite](examples/test_feature_examples.py) includes seven passing local tests covering all six groups and generic error handling. Run `python feature_examples.py` from `examples`, or run both test suites with `python -m unittest -v`. No AWS credentials, real records or live infrastructure are needed.

## Team

| Platform | Contributor |
|---|---|
| AWS backend and project leadership | America Zarrabal |
| iOS | Izabella Hermogenes |
| Android | Jessica Ortiz Diaz |
| .NET web | Janine Joyce Alayacyac |

[See what the application looked like in my teammate Izabella's portfolio.](https://izabellahermogenes.github.io/pawdata.html)

## About this repository

I created this repository to document my contribution to the project. It does not contain live endpoints, credentials, private data or the original team deployment packages.
