# JWT/RBAC Authentication System Test Suite

## Overview

This test suite validates the security, performance, and robustness of the JWT/RBAC authentication system. The tests are written using pytest with httpx for making HTTP requests.

## Test Categories

### A. Happy Path (Functionality)

1. Registration & Login - Verifies user creation, password hashing, and token issuance
2. RBAC Enforcement - Tests role-based access control for different user types

### B. Security & Negative Testing

1. Authentication Failure - Tests with wrong passwords, non-existent emails, and SQL injection payloads
2. Authorization Failure (RBAC) - Tests access control for different user roles
3. Token Tampering - Tests behavior when JWT tokens are modified
4. Token Expiry - Tests refresh token functionality

### C. Edge Cases & Performance

1. Malformed Input - Tests with empty strings, long strings, and invalid JSON
2. Concurrency - Tests for race conditions with simultaneous requests
3. Routing - Verifies that URL routing issues have been fixed

## How to Run Tests

```bash
# Run all tests
pytest tests/test_auth_system.py -v

# Run specific test class
pytest tests/test_auth_system.py::TestJWTAuthSystem::test_user_registration_and_login -v

# Run tests with coverage
pytest tests/test_auth_system.py --cov=.
```

## Test Interpretation Guide

### Expected Results

- All tests should pass with proper HTTP status codes
- Error responses should follow the standardized JSON format:
  ```json
  {
    "status": "fail",
    "code": <HTTP_STATUS_CODE>,
    "message": "...",
    "data": null
  }
  ```
- Security tests should properly reject invalid inputs
- RBAC enforcement should correctly restrict access based on user roles

### Test Coverage

The test suite should cover:

- All happy path scenarios (200 OK responses)
- All error scenarios (400, 401, 403, 404, etc.)
- Edge cases (malformed input, buffer overflows, SQL injection attempts)
- Performance scenarios (concurrent requests)

## Running the Tests

1. Ensure the Django application is running on http://localhost:8000
2. Install required dependencies:
   ```bash
   pip install pytest httpx pytest-cov
   ```
3. Run the full test suite:
   ```bash
   pytest tests/test_auth_system.py -v
   ```

## Test Descriptions

### test_user_registration_and_login

Verifies that:

- User registration creates accounts properly
- Passwords are properly hashed (cannot login with raw passwords)
- JWT tokens are issued correctly on successful authentication
- Invalid login attempts are properly rejected

### test_rbac_enforcement

Verifies that:

- Admin users can access admin endpoints
- Regular users can only access appropriate endpoints
- Role-based access control properly restricts access

### test_authentication_failure

Verifies that:

- Wrong passwords are rejected
- Non-existent emails are rejected
- SQL injection attempts are properly handled
- Malformed requests are rejected

### test_authorization_failure

Verifies that:

- Users cannot access endpoints outside their role permissions
- Proper 403 Forbidden responses are returned for unauthorized access

### test_token_tampering

Verifies that:

- Modified JWT tokens are rejected
- Proper 401 Unauthorized responses are returned for tampered tokens

### test_token_expiry

Verifies that:

- Refresh token functionality works correctly
- Expired access tokens are properly handled

### test_malformed_input

Verifies that:

- Empty string inputs are properly validated
- Excessively long inputs are properly handled
- Invalid JSON is properly rejected

### test_password_hashing

Verifies that:

- Passwords are properly hashed during registration
- Raw passwords cannot be used to authenticate
- Proper error responses are returned for failed authentication attempts

## Dependencies

- pytest
- httpx
- Django application running on localhost

## Expected Test Results

All tests should pass with:

- 200 OK for successful operations
- Appropriate error codes (400, 401, 403, 404) for failure cases
- Proper JSON error response format in all error cases
- No security vulnerabilities in input validation
- No race conditions in concurrent access
- Proper routing of API endpoints

The test suite provides comprehensive coverage of the authentication system's security, functionality, and robustness.
