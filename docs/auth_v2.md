# JWT Authentication System with RBAC

## Overview

This document describes the JWT Authentication System with Role-Based Access Control (RBAC) implemented in the application. The system provides secure authentication and authorization mechanisms for API access.

## Authentication Flow

### 1. User Registration

1. Client sends a POST request to `/api/v1/users/register/` with user details
2. System validates the request data using schema validation
3. Password is hashed using Django's built-in password hashing mechanism
4. User is created in the database
5. System generates JWT access and refresh tokens
6. Response includes tokens and user details

### 2. User Login

1. Client sends a POST request to `/api/v1/users/login/` with email and password
2. System validates credentials
3. If valid, system generates JWT access and refresh tokens
4. Response includes tokens and user details

### 3. Token Refresh

1. Client sends a POST request to `/api/v1/users/refresh/` with refresh token
2. System validates refresh token
3. If valid, system generates new access token
4. Response includes new access token

### 4. User Logout

1. Client sends a POST request to `/api/v1/users/logout/` with refresh token
2. System blacklists the refresh token in Redis
3. Response confirms successful logout

## API Endpoints

### Authentication Endpoints

| Endpoint                  | Method | Description                        |
| ------------------------- | ------ | ---------------------------------- |
| `/api/v1/users/register/` | POST   | Register a new user                |
| `/api/v1/users/login/`    | POST   | Authenticate user and get tokens   |
| `/api/v1/users/refresh/`  | POST   | Refresh access token               |
| `/api/v1/users/logout/`   | POST   | Logout and blacklist refresh token |
| `/api/v1/users/me/`       | GET    | Get current user details           |

### User Management Endpoints

| Endpoint              | Method    | Description    |
| --------------------- | --------- | -------------- |
| `/api/v1/users/`      | GET       | List all users |
| `/api/v1/users/{id}/` | GET       | Get user by ID |
| `/api/v1/users/{id}/` | PUT/PATCH | Update user    |
| `/api/v1/users/{id}/` | DELETE    | Delete user    |

## Security Features

### Password Security

- Passwords are hashed using Django's built-in password hashing mechanism
- Minimum password length of 8 characters
- Password must contain:
  - At least one uppercase letter
  - At least one lowercase letter
  - At least one digit
  - At least one special character

### JWT Token Security

- Access tokens are short-lived (15 minutes)
- Refresh tokens are long-lived (7 days) and stored in HttpOnly cookies
- Tokens are signed with HS256 algorithm
- Token revocation using Redis-based denylist

### Role-Based Access Control (RBAC)

- Users are assigned roles (admin, staff, etc.)
- Role permissions are defined in the RolePermission model
- Custom middleware checks user roles for API access
- Principle of Least Privilege is enforced (Deny by default)

## Error Handling

The system implements a global exception filter that intercepts all errors and returns standardized JSON responses:

```json
{
  "status": "fail",
  "code": <HTTP_STATUS>,
  "message": "...",
  "data": null
}
```

### Specific Error Responses

| Error Condition          | HTTP Status | Message                                            |
| ------------------------ | ----------- | -------------------------------------------------- |
| Database unreachable     | 503         | Service Unavailable - Database unreachable         |
| Token malformed/tampered | 400         | Bad Request - Request data is malformed or invalid |
| Token expired            | 401         | Unauthorized - Authentication required             |
| Insufficient Role        | 403         | Forbidden - Insufficient permissions               |

## Database Optimization

- Unique B-Tree index on the email field for O(log n) lookup
- Efficient database queries using Django ORM

## Redis Configuration

Redis is used for token revocation denylist:

```python
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379/1",
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        }
    }
}
```

## Schema Validation

All incoming request bodies are validated using Django REST Framework serializers with custom validation rules:

- Email format validation
- Password strength requirements
- Required field validation
- Unique field validation

## Running Database Migrations

To apply database migrations for the indexed fields:

```bash
python manage.py makemigrations
python manage.py migrate
```

The email field in the User model has a unique B-Tree index to ensure O(log n) lookup performance.

## Security Headers

The system implements the following security headers:

- HttpOnly cookies for refresh tokens
- Secure headers for sensitive data
- CORS configuration for cross-origin requests
- CSRF protection for form submissions

## Status Codes

| Code | Description                                  |
| ---- | -------------------------------------------- |
| 200  | OK - Request successful                      |
| 201  | Created - Resource created successfully      |
| 400  | Bad Request - Invalid request data           |
| 401  | Unauthorized - Authentication required       |
| 403  | Forbidden - Insufficient permissions         |
| 404  | Not Found - Resource does not exist          |
| 500  | Internal Server Error - Something went wrong |
| 503  | Service Unavailable - Database unreachable   |

## Implementation Notes

1. All passwords are one-way hashed and never touch the database in plain text
2. Token revocation is immediate using Redis-based denylist
3. Role-based access control follows the Principle of Least Privilege
4. Error handling provides consistent, standardized responses
5. Database optimization ensures efficient user lookups
6. Schema validation prevents "Garbage In, Garbage Out" scenarios
