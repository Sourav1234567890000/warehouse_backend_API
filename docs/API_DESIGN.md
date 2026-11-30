# API Design — Warehouse Management System

## 1. Overview

The backend exposes REST APIs consumed by the React frontend.

Local Base URL:

`http://127.0.0.1:8000/api/`

## 2. Authentication APIs

**POST `/api/token/`**
- Purpose: Obtain JWT access and refresh tokens.
- Status: Implemented and tested.

**POST `/api/token/refresh/`**
- Purpose: Refresh an access token.
- Status: Implemented.

## 3. RBAC Verification APIs

**GET `/api/accounts/admin-only/`**
- Access: Admin only.
- Status: Implemented and tested.

**GET `/api/accounts/auditor-only/`**
- Access: Auditor only.
- Status: Implemented and tested.

**GET `/api/accounts/technician-only/`**
- Access: Technician only.
- Status: Implemented and tested.

## 4. Planned Warehouse APIs

### Warehouse Map

**GET `/api/warehouse/locations/`**
- Retrieve all warehouse locations.

### Pallet Operations

**POST `/api/warehouse/load/`**
- Load a pallet into a storage location.

**POST `/api/warehouse/unload/`**
- Unload a pallet from its storage location.

**GET `/api/warehouse/pallets/`**
- Retrieve pallet inventory.

**GET `/api/warehouse/pallets/{id}/`**
- Retrieve individual pallet details.

### Shuttle

**GET `/api/warehouse/shuttle/`**
- Retrieve shuttle status.

### Auditor Dashboard

**GET `/api/warehouse/dashboard/`**
- Retrieve current occupancy statistics.

**GET `/api/warehouse/occupancy-history/`**
- Retrieve historical occupancy data.

### User Management

**GET `/api/accounts/users/`**
- Retrieve users.

**POST `/api/accounts/users/`**
- Create a user.

**PATCH `/api/accounts/users/{id}/`**
- Update user details or role.

**DELETE `/api/accounts/users/{id}/`**
- Remove user access.

## 5. API Conventions

- Use appropriate HTTP methods.
- Return JSON responses.
- Validate incoming data.
- Require JWT authentication for protected endpoints.
- Enforce role-based permissions on the backend.
- Return meaningful HTTP status codes.

## 6. Implementation Status

Authentication and RBAC verification APIs are implemented.

Warehouse, dashboard and user-management APIs are planned.

## 7. Role-Based Access Control Test Endpoints

GET /api/accounts/admin-only/ — ADMIN only.
GET /api/accounts/auditor-only/ — AUDITOR only.
GET /api/accounts/technician-only/ — TECHNICIAN only.
GET /api/accounts/admin-or-auditor/ — ADMIN and AUDITOR.
GET /api/accounts/admin-or-technician/ — ADMIN and TECHNICIAN.

## 8. Warehouse API Endpoints
- GET /api/warehouse/locations/ — List all warehouse locations with occupancy and pallet details. All authenticated users.
- GET /api/warehouse/shuttle/ — View shuttle status. All authenticated users.
- POST /api/warehouse/load/ — Load a pallet into an available storage location. ADMIN and TECHNICIAN.
- POST /api/warehouse/unload/ — Unload a pallet from an occupied location. ADMIN and TECHNICIAN.

## 9. User management

PATCH /api/accounts/users/<user_id>/ — update user details.
PATCH /api/accounts/users/<user_id>/password/ — reset password.
PATCH /api/accounts/users/<user_id>/deactivate/ — deactivate user.

