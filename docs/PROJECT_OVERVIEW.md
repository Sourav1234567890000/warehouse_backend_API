# Warehouse Management System — Backend Overview

## 1. Project Purpose

The Warehouse Management System (WMS) manages warehouse storage locations, pallet inventory, loading and unloading operations, and shuttle status.

The backend exposes REST APIs consumed by the React frontend.

## 2. Technology Stack

- Python 3.12
- Django 6.1
- Django REST Framework
- Simple JWT
- SQLite (local development)

## 3. Backend Architecture

The backend follows a modular Django application structure.

### config
Responsible for:
- Django project settings.
- Main URL configuration.
- Application registration.
- REST framework configuration.

### accounts
Responsible for:
- Custom user model.
- User roles.
- JWT authentication.
- Role-based permissions.
- User management.

### warehouse (planned)
Responsible for:
- Warehouse storage locations.
- Pallet inventory.
- Loading and unloading operations.
- Shuttle status.
- Occupancy information.

## 4. Request Flow

1. Frontend sends an HTTP request.
2. Django resolves the URL.
3. DRF authenticates the request using JWT.
4. Permission classes authorize the user's role.
5. The API view handles the request.
6. Serializers validate incoming data where applicable.
7. Models interact with the database.
8. DRF returns a JSON response.

## 5. Current Implementation Status

### Completed
- Django project setup.
- Custom user model.
- Three application roles: ADMIN, AUDITOR, TECHNICIAN.
- JWT authentication.
- Demo user seeding.
- Role-specific permission classes.
- Protected API views for individual roles.
- Implemented and tested individual-role and combined-role protected API views.

### Pending
- Warehouse data models.
- Pallet loading and unloading APIs.
- Warehouse map APIs.
- Shuttle status APIs.
- Auditor dashboard and occupancy history.
- Automated backend tests.
- Production deployment.