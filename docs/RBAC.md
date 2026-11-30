# Role-Based Access Control (RBAC)

## 1. Overview

The Warehouse Management System uses Role-Based Access Control (RBAC) to restrict API access based on the authenticated user's role.

Authentication is handled through JWT. Authorization is enforced using Django REST Framework permission classes.

## 2. Available Roles

| Role | Responsibilities |
|---|---|
| ADMIN | Full system access, user management and warehouse operations |
| AUDITOR | Inspect warehouse occupancy, pallet placement and dashboard statistics |
| TECHNICIAN | Perform pallet loading and unloading operations |

## 3. Permission Classes

Custom permission classes are defined in:

`accounts/permissions.py`

| Permission Class | Allowed Roles |
|---|---|
| IsAdmin | ADMIN |
| IsAuditor | AUDITOR |
| IsTechnician | TECHNICIAN |
| IsAdminOrAuditor | ADMIN, AUDITOR |
| IsAdminOrTechnician | ADMIN, TECHNICIAN |

DRF's built-in `IsAuthenticated` permission is used to ensure that a user is logged in.

## 4. How Authorization Works

1. Client sends a request with a JWT access token.
2. JWT authentication identifies the user.
3. DRF executes the configured permission classes.
4. Custom permission classes check the user's role.
5. If permission is granted, the API view executes.
6. Otherwise, DRF rejects the request.

## 5. Current Protected API Endpoints

The following endpoints are implemented to verify role-based authorization.

- `GET /api/accounts/admin-only/` — ADMIN
- `GET /api/accounts/auditor-only/` — AUDITOR
- `GET /api/accounts/technician-only/` — TECHNICIAN
- `GET /api/accounts/admin-or-auditor/` — ADMIN, AUDITOR
- `GET /api/accounts/admin-or-technician/` — ADMIN, TECHNICIAN

These endpoints are currently used to verify individual-role and combined-role authorization.

## 6. Authorization Test Results

All five protected endpoints were tested using the three demo accounts.

**Admin-only**
- Admin: 200
- Auditor: 403
- Technician: 403

**Auditor-only**
- Admin: 403
- Auditor: 200
- Technician: 403

**Technician-only**
- Admin: 403
- Auditor: 403
- Technician: 200

**Admin-or-auditor**
- Admin: 200
- Auditor: 200
- Technician:

## 7. Planned Authorization Rules

The following permissions will be applied to actual warehouse APIs:

| Feature | Admin | Auditor | Technician |
| View warehouse map | Yes | Yes | Yes |
| View pallet details | Yes | Yes | Yes |
| View shuttle status | Yes | Yes | Yes |
| Auditor dashboard | Yes | Yes | No |
| Load pallets | Yes | No | Yes |
| Unload pallets | Yes | No | Yes |
| Manage users | Yes | No | No |

**Note:** Individual-role test endpoints are implemented. Authorization for actual warehouse operations is still pending.