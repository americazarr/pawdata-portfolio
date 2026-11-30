# PawData | AWS Cloud Architecture & Systems Integration

**Academic team project · January–March 2026 · Backend developer and project lead**

PawData is a cross-platform pet health management application that brings pet profiles, medical records, photos, reminders and community interactions together.

## My contribution

I developed the AWS backend and coordinated integration across a four-person team working on Android, iOS and .NET web applications. My responsibilities included cloud configuration, Python development, REST API integration, PostgreSQL data management, troubleshooting and technical documentation.

- Developed backend functionality using AWS Lambda and Python 3.11.
- Integrated REST APIs through Amazon API Gateway and relational data through Amazon RDS (PostgreSQL).
- Integrated Amazon S3 for photo storage and Amazon SES for password recovery emails.
- Coordinated feature planning and troubleshooting across client platforms.
- Documented 36 API operations and supported cross-platform testing.

## Architecture

```mermaid
flowchart TD
  A["Android client"] --> G["Amazon API Gateway"]
  B["iOS client"] --> G
  C[".NET web client"] --> G
  G --> L["AWS Lambda · Python"]
  L --> D["Amazon RDS · PostgreSQL"]
  L --> S["Amazon S3 · Photos"]
  L --> E["Amazon SES · Email"]
```

## Backend capabilities

| Area | Functionality |
|---|---|
| Accounts | Registration, login, sessions, password recovery and account management |
| Profiles | User information and profile photos |
| Pets | Pet profiles, species and breeds |
| Health records | Record management and associated photos |
| Community | Chatrooms, events and messaging |
| Notifications | Reminders, read status and unread counts |
| Support | Contact forms and categories |

## Project evidence

- **33 Lambda deployment packages** retained in the project archive.
- **36 documented API operations** in the original team's testing report.
- Original application functionality was tested during the academic project. The subsequently restored environment has not been revalidated end-to-end.

A Lambda function can serve multiple API operations, and some media operations use S3 directly.

## Team

| Workstream | Contributor |
|---|---|
| AWS backend and project leadership | America Zarrabal |
| iOS | Izabella Hermogenes |
| Android | Jessica Ortiz Diaz |
| .NET web | Janine Joyce Alayacyac |

[View the team's application interface showcase by Izabella](https://izabellahermogenes.github.io/pawdata.html)

## Skills demonstrated

AWS · Python · PostgreSQL · SQL · REST APIs · Cloud infrastructure · Systems integration · Application troubleshooting · Technical documentation · Project coordination

## Portfolio scope

This is an academic project case study, not a live application or a distribution of the original team source code. Credentials, live endpoints, private data and original deployment packages are intentionally excluded.
