# Warehouse Management API

Backend application for the Warehouse Management System, built using Django and Django REST Framework.

## Tech Stack

- Python 3.12
- Django 6.1.3
- Django REST Framework 3.18.3
- Django REST Framework SimpleJWT
- python-dotenv
- SQLite

## Project Structure

text
warehouse_backend/
├── accounts/
│   ├── management/
│   │   └── commands/
│   │       └── seed_demo.py
│   ├── migrations/
│   ├── models.py
│   ├── admin.py
│   └── apps.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── venv/
├── .env
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md


## Prerequisites

- Python 3.12+
- pip

## Local Setup

### 1. Clone the repository


git clone <repository-url>
cd warehouse_backend


### 2. Create a virtual environment


python3 -m venv venv


### 3. Activate the virtual environment


source venv/bin/activate


### 4. Install dependencies


pip install -r requirements.txt


### 5. Configure environment variables

Create a `.env` file in the backend root directory.

Configure the following variables:

env
EVAL_ADMIN_USERNAME=demo_admin
EVAL_ADMIN_PASSWORD=

EVAL_AUDITOR_USERNAME=demo_auditor
EVAL_AUDITOR_PASSWORD=

EVAL_TECHNICIAN_USERNAME=demo_technician
EVAL_TECHNICIAN_PASSWORD=


Passwords must contain 12–128 characters and must not contain whitespace.

Never commit actual credentials to version control.



### 6. Apply database migrations


python manage.py migrate


### 7. Seed demo users


python manage.py seed_demo


This command creates or updates the three evaluation accounts using the configured environment variables.

### 8. Start the development server


python manage.py runserver


The backend will be available at:

http://127.0.0.1:8000/

## Authentication

Authentication is implemented using Django REST Framework and SimpleJWT.

### JWT Endpoints

| Method | Endpoint | Purpose |

| POST | `/api/token/` | Obtain access and refresh tokens |
| POST | `/api/token/refresh/` | Refresh an access token |

JWT authentication has been configured as the default authentication mechanism in Django REST Framework.

### User Model

The application uses a custom `WarehouseUser` model extending Django's `AbstractUser`.

Supported application roles:

- `ADMIN`
- `AUDITOR`
- `TECHNICIAN`

Application roles are separate from Django's built-in staff and superuser permissions.

## Demo User Seeding

A custom Django management command is available to create the three evaluation accounts.

markdown
### Seed warehouse data

python manage.py <your_warehouse_seed_command>

Creates locations A1–E5 and the default shuttle. Safe to run again.

2. Hosted setup

markdown
## Local and hosted differences
- Local uses SQLite (`SQLITE_PATH` optional).
- Hosted uses Postgres through `DATABASE_URL`.
- Hosted also sets `SECRET_KEY`, `DEBUG=False`, `DJANGO_ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS`.
- `select_for_update()` locks rows on Postgres; SQLite ignores it.

3. Occupancy history

markdown
## Occupancy history
One row per date. Load and unload update that day's counts.
A day with no activity may have no row.

4. Limitations

markdown
## Known limitations
- Unload uses the location only, so a stale screen could unload a newer pallet.
- Unloaded pallet numbers and barcodes cannot be reused.


### Environment Variables

The seed command reads six environment variables:

- `EVAL_ADMIN_USERNAME`
- `EVAL_ADMIN_PASSWORD`
- `EVAL_AUDITOR_USERNAME`
- `EVAL_AUDITOR_PASSWORD`
- `EVAL_TECHNICIAN_USERNAME`
- `EVAL_TECHNICIAN_PASSWORD`

Django database configuration:

- `SQLITE_PATH`: Optional path to the SQLite database file. Defaults to `db.sqlite3` in the backend project directory when not provided.

### Validation and Security

- All six environment variables are required.
- Passwords must contain 12–128 characters.
- Passwords containing whitespace are rejected.
- Demo usernames must be unique.
- Passwords are hashed using Django's `set_password()`.
- Existing demo accounts are updated rather than duplicated.
- Database operations use `transaction.atomic()` to prevent partial updates.
- Credentials are not hardcoded in the source code.

### Verification

The seed command was tested successfully.

The following invalid scenarios were tested:

1. Empty admin username.
2. Auditor password containing whitespace.
3. Technician password shorter than 12 characters.

Invalid configurations were rejected before database operations began.

## Current Implementation Status

- [x] Python virtual environment setup.
- [x] Django installation.
- [x] Django REST Framework installation.
- [x] Django project initialized.
- [x] Accounts application created and registered.

custom user
- [x] Custom `WarehouseUser` model created using `AbstractUser`.
- [x] Roles defined: ADMIN, AUDITOR, TECHNICIAN.
- [x] `AUTH_USER_MODEL` configured.

- [x] Initial database migrations applied successfully.

JWT-RBAC
- [x] Installed Django REST Framework SimpleJWT.
- [x] Configured JWT authentication.
- [x] Added login endpoint (`/api/token/`).
- [x] Added token refresh endpoint (`/api/token/refresh/`).
- [x] Verified token generation using Postman.
- [x] Created custom management command for demo user seeding.
- [x] Added environment-based demo credentials.
- [x] Implemented username and password validation.
- [x] Implemented secure password hashing.
- [x] Added atomic database transactions.
- [x] Implemented repeatable demo user creation and updates.
- [x] Tested successful seeding and invalid credential scenarios.
- [X] Custom DRF permission classes.
- [X] Admin-only API view.
- [X] JWT authentication + role authorization.
- [X] Verified admin access and auditor/technician rejection.
- [x] Verified admin access (200 OK).
- [x] Verified auditor and technician rejection (403 Forbidden).
- [x] Admin-only API endpoint with role authorization.
- [x] Auditor-only API endpoint with role authorization.
- [x] Technician-only API endpoint with role authorization.
- [x] Tested all three endpoints against all three demo roles. 
- [x] Implemented custom DRF permission classes for ADMIN, AUDITOR, and TECHNICIAN.
- [x] Implemented combined permissions for ADMIN/AUDITOR and ADMIN/TECHNICIAN.
- [x] Created individual-role and combined-role protected API endpoints.
- [x] Tested all five endpoints against all three demo roles (15 authorization checks).

warehouse
- [x] Item model
- [x] Pallet model with item relationship and stock status
- [x] StorageLocation model with pallet relationship
- [x] Shuttle model
- [x] OccupancyHistory model
- [x] Initial warehouse migrations generated and applied
    warehouse/seed
    - [x] Idempotent warehouse seed command
    - [x] Initialize all 25 warehouse locations (A1–E5)
    - [x] Configure A1 as the transfer point
    - [x] Initialize the default shuttle (SHUTTLE-01)
- [x] Authenticated warehouse location listing API (GET /api/warehouse/locations/)
- [x] Authenticated shuttle status API (GET /api/warehouse/shuttle/)

Pallet loading
- [x] Load pallet API with Admin/Technician authorization
- [x] Validate destination existence, transfer-point restriction and occupancy
- [x] Validate duplicate pallet numbers and barcodes
- [x] Create Item and Pallet records and assign destination
- [x] Atomic database transaction for pallet loading
- [x] Test successful pallet loading
- [x] Test all five loading failure scenarios
pallet unloading
- [x] Unload pallet API (POST /api/warehouse/unload/)
- [x] Admin/Technician authorization for pallet unloading
- [x] Validate location existence, transfer-point restriction and occupancy
- [x] Mark unloaded pallet as UNLOADED and clear storage location
- [x] Test successful pallet unloading
- [x] Test unload failure: nonexistent location
- [x] Test unload failure: transfer point A1
- [x] Test unload failure: empty location
- [x] Current occupancy statistics service
- [x] Exclude transfer point A1 from storage capacity
Occupancy and histoy dash
- [x] Occupied and free location counts
- [x] Occupancy dashboard API (GET /api/warehouse/dashboard/occupancy/)
- [x] Admin/Auditor authorization for occupancy dashboard
- [x] Test dashboard access with authorized and unauthorized roles
- [x] Daily occupancy snapshot service
- [x] One snapshot per day using update_or_create
- [x] Configure Django timezone to Asia/Kolkata
- [x] Verify duplicate snapshots are prevented
- [x] Occupancy history retrieval service (last 7 calendar days)
- [x] Occupancy history serializer
- [x] Occupancy history API (GET /api/warehouse/dashboard/history/)
- [x] Admin/Auditor authorization for occupancy history
- [x] Test authorized and unauthorized access
Daily snapshot
- [x] Daily occupancy snapshot management command
- [x] Test management command execution
- [x] Verify daily snapshot idempotency

Admin-user-management
- [x] Admin-only user creation API
- [x] User creation serializer with validation
- [x] Password hashing using set_password()
- [x] Restrict role assignment to Auditor and Technician
- [x] Verify Admin access and Technician denial
- [x] Admin-only user listing API
- [x] Admin-only user creation API
- [x] User listing serializer (password excluded)
- [x] Verify Admin access and Technician denial
- [x] Admin-only user deactivation API
- [x] Prevent self-deactivation
- [x] Preserve user records using is_active
- [x] Verify deactivated user cannot log in
- [x] Verify password reset (new password works, old password rejected)

SQLlite DB
- [x] Support custom SQLite database path through SQLITE_PATH
- [x] Verify migrations using a separate SQLite database

### Pending Implementation

- [ ] Final review of API validation and error handling across all endpoints.
- [ ] Frontend production deployment and final integration verification.
- [ ] Final submission verification, including repository SHAs and deployment availability.

### Evaluator Configuration

The root-level `evaluation.json` file configures automated evaluation setup.

It runs the following commands:

1. `seed_demo` — creates or updates evaluation accounts using environment variables.
2. `seed_warehouse` — initializes warehouse locations and shuttle.
3. `seed_history` — creates sample occupancy history.

The readiness endpoint is `/health/`, which returns HTTP 200 without authentication.