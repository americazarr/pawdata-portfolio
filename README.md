# PawData — My work on the AWS backend

**Acsenda School of Management | January–March 2026**

I worked on PawData as part of a four-person team during my Management Information Systems program. We developed an application for pet owners to keep track of their pets' health records, appointments and daily care. Each of us was responsible for a different part of the application. I was responsible for the AWS backend and also led the project.

## What I worked on

We started by discussing the information that each screen would need and defining the fields for the database tables. I then worked on the Lambda functions in Python, connected them to PostgreSQL and created the APIs that my teammates needed to implement their features.

I documented 36 API operations, including the methods and expected data, so that the Android, iOS and web developers could work with the same information. We kept track of their implementation progress and addressed questions and issues as they came up.

## How the backend was organized


```mermaid
flowchart TD
  A["Android client"] --> G["Amazon API Gateway"]
  B["iOS client"] --> G
  C[".NET web client"] --> G
  G --> L["AWS Lambda · Python 3.11"]
  L --> D["Amazon RDS · PostgreSQL"]
  L --> S["Amazon S3 · Photos"]
  L --> E["Amazon SES · Email"]
```

The main AWS services I used were Lambda for the Python functions, API Gateway for the REST APIs, RDS for PostgreSQL, S3 for images and SES for password recovery emails.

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

## Team

| Platform | Contributor |
|---|---|
| AWS backend and project leadership | America Zarrabal |
| iOS | Izabella Hermogenes |
| Android | Jessica Ortiz Diaz |
| .NET web | Janine Joyce Alayacyac |

[See what the application looked like in my teammate Izabella's portfolio.](https://izabellahermogenes.github.io/pawdata.html)

## About this repository

I created this repository to document my part of the academic project. It does not contain live endpoints, credentials, private data or the original team deployment packages.
