# Authentication — Warehouse Management System

## 1. Overview

The backend uses JSON Web Token (JWT) authentication through Django REST Framework Simple JWT.

Users must authenticate before accessing protected API endpoints.

## 2. Authentication Technology

- Django REST Framework
- djangorestframework-simplejwt
- JWT access tokens
- JWT refresh tokens

## 3. User Model

The project uses a custom `WarehouseUser` model extending Django's `AbstractUser`.

Each user has a role:

| Role | Description |
|---|---|
| ADMIN | Full system access |
| AUDITOR | Read-only warehouse inspection and dashboard access |
| TECHNICIAN | Warehouse loading and unloading operations |

## 4. Authentication Endpoints

### Obtain JWT Token

**Endpoint:** `POST /api/token/`

Accepts user credentials and returns:

- Access token
- Refresh token

Example request:

```json
{
    "username": "demo_admin",
    "password": "<password>"
}
```

### Refresh JWT Token

**Endpoint:** `POST /api/token/refresh/`

Accepts a valid refresh token and returns a new access token.

Example request:

```json
{
    "refresh": "<refresh_token>"
}
```

## 5. Authentication Flow

1. User submits username and password.
2. Simple JWT validates the credentials.
3. Backend generates access and refresh tokens.
4. Frontend stores the tokens using an appropriate security strategy.
5. Frontend sends the access token with protected API requests.

Authorization header:

```text
Authorization: Bearer <access_token>
```

6. DRF's JWT authentication class validates the token.
7. The authenticated user becomes available through `request.user`.

## 6. Demo User Seeding

The project provides a custom management command:

```bash
python manage.py seed_demo
```

It creates or updates three demo accounts:

- `demo_admin`
- `demo_auditor`
- `demo_technician`

Credentials are supplied through environment variables.

Required variables:

- `EVAL_ADMIN_USERNAME`
- `EVAL_ADMIN_PASSWORD`
- `EVAL_AUDITOR_USERNAME`
- `EVAL_AUDITOR_PASSWORD`
- `EVAL_TECHNICIAN_USERNAME`
- `EVAL_TECHNICIAN_PASSWORD`

Passwords must contain 12–128 characters and must not contain whitespace.

Passwords are hashed using Django's password-hashing mechanism. Credentials are never hardcoded in the application.

## 7. Authentication vs Authorization

Authentication answers:

**Who is the user?**

Authorization answers:

**What is the user allowed to access?**

JWT authentication establishes the user's identity. DRF permission classes enforce role-based access.

See [RBAC.md](./RBAC.md) for authorization rules.