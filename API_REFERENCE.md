# PawData — API operations

During the project I documented the operations my teammates needed for their Android, iOS and web features. This reference summarizes the 36 entries in our original Android integration status report. The methods and status below reflect that report, not a new test of the restored application.

**36 operations documented; 35 marked tested and working; password reset marked tested.**

## Accounts and profiles

| # | Operation | HTTP method | Original test status |
|---:|---|---|---|
| 1 | User registration | POST | Tested and working |
| 2 | Login | POST | Tested and working |
| 3 | Forgot password | POST | Tested and working |
| 4 | Reset password | POST | Tested |
| 5 | Retrieve user profile | GET | Tested and working |
| 6 | Update user profile | PUT | Tested and working |
| 7 | Upload profile photo | PUT | Tested and working |
| 8 | Delete user account | DELETE | Tested and working |

## Pets and reference data

| # | Operation | HTTP method | Original test status |
|---:|---|---|---|
| 9 | View pets | GET | Tested and working |
| 10 | Add pets | POST | Tested and working |
| 11 | Update pets | PUT | Tested and working |
| 12 | Delete pets | DELETE | Tested and working |
| 13 | Get pet photo upload URL | GET | Tested and working |
| 14 | Upload pet photo | PUT | Tested and working |
| 15 | Save pet photo URL | PUT | Tested and working |
| 16 | Retrieve species | GET | Tested and working |
| 17 | Retrieve breeds | GET | Tested and working |

## Health records

| # | Operation | HTTP method | Original test status |
|---:|---|---|---|
| 18 | Create records | POST | Tested and working |
| 19 | View records | GET | Tested and working |
| 20 | Update records | PUT | Tested and working |
| 21 | Delete records | DELETE | Tested and working |
| 22 | Get record photo upload URL | GET | Tested and working |
| 23 | Upload record photo to S3 | PUT | Tested and working |
| 24 | Save record photo | PUT | Tested and working |
| 25 | Retrieve record photos | GET | Tested and working |
| 26 | Delete record photo | DELETE | Tested and working |

## Community

| # | Operation | HTTP method | Original test status |
|---:|---|---|---|
| 27 | Send message | POST | Tested and working |
| 28 | Retrieve message | POST | Tested and working |
| 29 | Retrieve events | GET | Tested and working |
| 30 | Retrieve chatrooms | GET | Tested and working |

## Notifications

| # | Operation | HTTP method | Original test status |
|---:|---|---|---|
| 31 | Retrieve notifications | GET | Tested and working |
| 32 | Mark notification as read | POST | Tested and working |
| 33 | Create reminder notifications | POST | Tested and working |
| 34 | Unread notification count | GET | Tested and working |

## Contact

| # | Operation | HTTP method | Original test status |
|---:|---|---|---|
| 35 | Contact us | POST | Tested and working |
| 36 | Contact us categories | GET | Tested and working |

## Notes

- I archived 33 Lambda deployment packages. The count of API operations is different from the count of functions because some functions handle multiple operations and photo uploads can use S3 directly.
- This is a historical portfolio reference, not a live API specification. URLs, request payloads, credentials and original test data are excluded.
- The restored environment has not been revalidated end-to-end.

[Back to the project overview](README.md)
