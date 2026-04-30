# InnoIgniter Edu-Core ERP Frontend Guide

## Overview

This guide provides comprehensive instructions for developing frontend applications that integrate with the InnoIgniter Edu-Core ERP backend API. The backend exposes a RESTful API at `http://localhost:8000/api/v1/` that can be consumed by any frontend framework (React, Vue, Angular, etc.).

## Prerequisites

- Node.js (v14+)
- npm or yarn package manager
- Modern web browser
- Basic knowledge of JavaScript/TypeScript and REST APIs

## API Integration

### Base URL

All API requests should be made to: `http://localhost:8000/api/v1/`

### Authentication

The API uses JWT (JSON Web Token) authentication. All API requests requiring authentication must include the `Authorization` header:

```
Authorization: Bearer <your_jwt_token>
```

### API Response Format

All API responses follow a standardized JSON structure:

```json
{
  "status": "success|fail|error",
  "code": "HTTP status code",
  "message": "Response message",
  "data": "Response data"
}
```

## Frontend Development Setup

### 1. Project Structure

Recommended frontend project structure:

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/        # Reusable UI components
│   ├── pages/             # Page components
│   ├── services/          # API service files
│   ├── utils/             # Utility functions
│   ├── assets/            # Images, styles, etc.
│   └── App.js             # Main application component
├── package.json
└── src/
```

### 2. API Service Layer

Create a service file to handle API calls:

```javascript
// src/services/api.js
const API_BASE = 'http://localhost:8000/api/v1';

class ApiService {
  constructor() {
    this.baseURL = API_BASE;
    this.token = localStorage.getItem('access_token');
  }

  setAuthToken(token) {
    this.token = token;
    localStorage.setItem('access_token', token);
  }

  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    const config = {
      headers: {
        'Content-Type': 'application/json',
        ...(this.token && { 'Authorization': `Bearer ${this.token}` })
      },
      ...options
    };

    if (options.body && typeof options.body === 'object') {
      config.body = JSON.stringify(options.body);
    }

    const response = await fetch(url, {
      ...config,
      method: options.method || 'GET'
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.message || 'API request failed');
    }

    return data;
  }

  // Authentication endpoints
  async login(credentials) {
    const response = await this.request('/users/login/', {
      method: 'POST',
      body: credentials
    });

    if (response.access) {
      this.setAuthToken(response.access);
    }

    return response;
  }

  async register(userData) {
    return await this.request('/users/register/', {
      method: 'POST',
      body: userData
    });
  }

  async refreshToken(refreshToken) {
    return await this.request('/users/refresh/', {
      method: 'POST',
      body: { refresh: refreshToken }
    });
  }

  // User endpoints
  async getCurrentUser() {
    return await this.request('/users/me/');
  }

  async getUsers() {
    return await this.request('/users/');
  }

  // Department endpoints
  async getDepartments() {
    return await this.request('/departments/');
  }

  // Role Permission endpoints
  async getRolePermissions() {
    return await this.request('/role-permissions/');
  }

  // CRM / Enquiries endpoints
  async getEnquiries(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/enquiries/?${queryString}`);
  }

  async createEnquiry(enquiryData) {
    return await this.request('/enquiries/', {
      method: 'POST',
      body: enquiryData
    });
  }

  async updateEnquiry(id, enquiryData) {
    return await this.request(`/enquiries/${id}/', {
      method: 'PUT',
      body: enquiryData
    });
  }

  async deleteEnquiry(id) {
    return await this.request(`/enquiries/${id}/', {
      method: 'DELETE'
    });
  }

  async convertEnquiryToStudent(id) {
    return await this.request(`/enquiries/${id}/convert_to_student/', {
      method: 'POST'
    });
  }

  // Academics endpoints
  async getMajors() {
    return await this.request('/majors/');
  }

  async getSubjects(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/subjects/?${queryString}`);
  }

  // Intake Management endpoints
  async getIntakes(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/intakes/?${queryString}`);
  }

  async openIntake(id) {
    return await this.request(`/intakes/${id}/open_intake/', {
      method: 'POST'
    });
  }

  async closeIntake(id) {
    return await this.request(`/intakes/${id}/close_intake/', {
      method: 'POST'
    });
  }

  async getAcademicEvents(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/academic-events/?${queryString}`);
  }

  // Student Lifecycle endpoints
  async getStudents(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/students/?${queryString}`);
  }

  async createStudent(studentData) {
    return await this.request('/students/', {
      method: 'POST',
      body: studentData
    });
  }

  async getEnrollments(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/enrollments/?${queryString}`);
  }

  async createEnrollment(enrollmentData) {
    return await this.request('/enrollments/', {
      method: 'POST',
      body: enrollmentData
    });
  }

  async activateEnrollment(id) {
    return await this.request(`/enrollments/${id}/activate/', {
      method: 'POST'
    });
  }

  async promoteEnrollment(id) {
    return await this.request(`/enrollments/${id}/promote/', {
      method: 'POST'
    });
  }

  async interruptEnrollment(id, reasonData) {
    return await this.request(`/enrollments/${id}/interrupt/', {
      method: 'POST',
      body: reasonData
    });
  }

  async dropoutEnrollment(id, reasonData) {
    return await this.request(`/enrollments/${id}/dropout/', {
      method: 'POST',
      body: reasonData
    });
  }

  async rejoinEnrollment(id) {
    return await this.request(`/enrollments/${id}/rejoin/', {
      method: 'POST'
    });
  }

  async getSOPChecklists() {
    return await this.request('/sop-checklists/');
  }

  async updateSOPChecklist(id, checklistData) {
    return await this.request(`/sop-checklists/${id}/', {
      method: 'PUT',
      body: checklistData
    });
  }

  async updateSOPChecklistPartial(id, checklistData) {
    return await this.request(`/sop-checklists/${id}/update_checklist/', {
      method: 'PATCH',
      body: checklistData
    });
  }

  // Finance System endpoints
  async getInvoices(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/invoices/?${queryString}`);
  }

  async createInvoice(invoiceData) {
    return await this.request('/invoices/', {
      method: 'POST',
      body: invoiceData
    });
  }

  async generateSemesterInvoices(generationData) {
    return await this.request('/invoices/generate_semester_invoices/', {
      method: 'POST',
      body: generationData
    });
  }

  async getPayments(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/payments/?${queryString}`);
  }

  async processPayment(paymentData) {
    return await this.request('/payments/', {
      method: 'POST',
      body: paymentData
    });
  }

  async getOverdueInvoices() {
    return await this.request('/payments/overdue/');
  }

  // Exam System endpoints
  async getExams(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/exams/?${queryString}`);
  }

  async createExam(examData) {
    return await this.request('/exams/', {
      method: 'POST',
      body: examData
    });
  }

  async setQuestionPaper(id) {
    return await this.request(`/exams/${id}/set_paper/', {
      method: 'POST'
    });
  }

  async approveQuestionPaper(id) {
    return await this.request(`/exams/${id}/approve_paper/', {
      method: 'POST'
    });
  }

  async getQuestionPapers(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/question-papers/?${queryString}`);
  }

  async createQuestionPaper(paperData) {
    return await this.request('/question-papers/', {
      method: 'POST',
      body: paperData
    });
  }

  async reviewQuestionPaper(id, reviewData) {
    return await this.request(`/question-papers/${id}/review/', {
      method: 'POST',
      body: reviewData
    });
  }

  async getResults(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/results/?${queryString}`);
  }

  async createResult(resultData) {
    return await this.request('/results/', {
      method: 'POST',
      body: resultData
    });
  }

  async releaseResult(id) {
    return await this.request(`/results/${id}/release/', {
      method: 'POST'
    });
  }

  async getWithheldResults() {
    return await this.request('/results/withheld/');
  }

  // Notification System endpoints
  async getNotifications(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/notifications/?${queryString}`);
  }

  async markNotificationAsRead(id) {
    return await this.request(`/notifications/${id}/mark_as_read/', {
      method: 'PATCH'
    });
  }

  async markAllNotificationsAsRead() {
    return await this.request('/notifications/mark_all_as_read/', {
      method: 'PATCH'
    });
  }

  async getUnreadNotificationCount() {
    return await this.request('/notifications/unread_count/');
  }

  async sendExamReminder(reminderData) {
    return await this.request('/notifications/send_exam_reminder/', {
      method: 'POST',
      body: reminderData
    });
  }

  async sendOverdueNotifications() {
    return await this.request('/notifications/send_overdue_notifications/', {
      method: 'POST'
    });
  }

  // HR System endpoints
  async getStaff(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/staff/?${queryString}`);
  }

  async createStaff(staffData) {
    return await this.request('/staff/', {
      method: 'POST',
      body: staffData
    });
  }

  async getTrainings(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/trainings/?${queryString}`);
  }

  async createTraining(trainingData) {
    return await this.request('/trainings/', {
      method: 'POST',
      body: trainingData
    });
  }

  // Audit System endpoints
  async getAuditLogs(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return await this.request(`/audit-logs/?${queryString}`);
  }
}

export default new ApiService();
```

### 3. Authentication Flow

```javascript
// Example login implementation
import api from "./services/api";

class AuthService {
  async login(email, password) {
    try {
      const response = await api.login({ email, password });

      if (response.access) {
        // Store tokens
        localStorage.setItem("access_token", response.access);
        localStorage.setItem("refresh_token", response.refresh);
        return response;
      }
    } catch (error) {
      throw new Error("Login failed: " + error.message);
    }
  }

  logout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
  }

  isAuthenticated() {
    return !!localStorage.getItem("access_token");
  }

  getCurrentUser() {
    return api.getCurrentUser();
  }
}

export default new AuthService();
```

## Frontend Components

### 1. Login Component

```jsx
// src/components/Login.jsx
import React, { useState } from "react";
import api from "../services/api";
import AuthService from "../services/auth";

const Login = ({ onLogin }) => {
  const [credentials, setCredentials] = useState({ email: "", password: "" });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await AuthService.login(
        credentials.email,
        credentials.password,
      );
      onLogin(response.user);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-form">
      <h2>Login</h2>
      {error && <div className="error">{error}</div>}
      <form onSubmit={handleLogin}>
        <input
          type="email"
          placeholder="Email"
          value={credentials.email}
          onChange={(e) =>
            setCredentials({ ...credentials, email: e.target.value })
          }
        />
        <input
          type="password"
          placeholder="Password"
          value={credentials.password}
          onChange={(e) =>
            setCredentials({ ...credentials, password: e.target.value })
          }
        />
        <button type="submit" disabled={loading}>
          {loading ? "Logging in..." : "Login"}
        </button>
      </form>
    </div>
  );
};

export default Login;
```

### 2. Dashboard Component

```jsx
// src/components/Dashboard.jsx
import React, { useState, useEffect } from "react";
import api from "../services/api";
import AuthService from "../services/auth";

const Dashboard = () => {
  const [user, setUser] = useState(null);
  const [enquiries, setEnquiries] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      try {
        const userData = await AuthService.getCurrentUser();
        setUser(userData);

        const enquiryData = await api.getEnquiries();
        setEnquiries(enquiryData.results || enquiryData);
      } catch (error) {
        console.error("Failed to load data:", error);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div>
      <h1>Dashboard</h1>
      {user && (
        <div>
          <h2>
            Welcome, {user.first_name} {user.last_name}!
          </h2>
          <p>Role: {user.role}</p>
        </div>
      )}

      <h3>Recent Enquiries</h3>
      <ul>
        {enquiries.map((enquiry) => (
          <li key={enquiry.id}>
            {enquiry.name} - {enquiry.status}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default Dashboard;
```

## API Endpoints Reference

### Authentication Endpoints

- `POST /api/v1/users/login/` - User login
- `POST /api/v1/users/register/` - User registration
- `POST /api/v1/users/refresh/` - Token refresh
- `GET /api/v1/users/me/` - Get current user

### Users & Departments

- `GET /api/v1/users/` - List users
- `POST /api/v1/users/` - Create user
- `GET /api/v1/users/{id}/` - Get user
- `PUT /api/v1/users/{id}/` - Update user
- `DELETE /api/v1/users/{id}/` - Delete user
- `GET /api/v1/departments/` - List departments
- `POST /api/v1/departments/` - Create department

### CRM / Enquiries

- `GET /api/v1/enquiries/` - List enquiries
- `POST /api/v1/enquiries/` - Create enquiry
- `GET /api/v1/enquiries/{id}/` - Get enquiry
- `PUT /api/v1/enquiries/{id}/` - Update enquiry
- `DELETE /api/v1/enquiries/{id}/` - Delete enquiry
- `POST /api/v1/enquiries/{id}/convert_to_student/` - Convert to student

### Academics

- `GET /api/v1/majors/` - List majors
- `POST /api/v1/majors/` - Create major
- `GET /api/v1/majors/{id}/` - Get major
- `PUT /api/v1/majors/{id}/` - Update major
- `DELETE /api/v1/majors/{id}/` - Delete major
- `GET /api/v1/subjects/` - List subjects
- `POST /api/v1/subjects/` - Create subject
- `GET /api/v1/subjects/{id}/` - Get subject
- `PUT /api/v1/subjects/{id}/` - Update subject
- `DELETE /api/v1/subjects/{id}/` - Delete subject

### Intake Management

- `GET /api/v1/intakes/` - List intakes
- `POST /api/v1/intakes/` - Create intake
- `GET /api/v1/intakes/{id}/` - Get intake
- `PUT /api/v1/intakes/{id}/` - Update intake
- `DELETE /api/v1/intakes/{id}/` - Delete intake
- `POST /api/v1/intakes/{id}/open_intake/` - Open intake
- `POST /api/v1/intakes/{id}/close_intake/` - Close intake
- `GET /api/v1/academic-events/` - List academic events
- `POST /api/v1/academic-events/` - Create academic event

### Student Lifecycle

- `GET /api/v1/students/` - List students
- `POST /api/v1/students/` - Create student
- `GET /api/v1/students/{id}/` - Get student
- `PUT /api/v1/students/{id}/` - Update student
- `DELETE /api/v1/students/{id}/` - Delete student
- `GET /api/v1/enrollments/` - List enrollments
- `POST /api/v1/enrollments/` - Create enrollment
- `GET /api/v1/enrollments/{id}/` - Get enrollment
- `PUT /api/v1/enrollments/{id}/` - Update enrollment
- `DELETE /api/v1/enrollments/{id}/` - Delete enrollment
- `POST /api/v1/enrollments/{id}/activate/` - Activate enrollment
- `POST /api/v1/enrollments/{id}/promote/` - Promote student
- `POST /api/v1/enrollments/{id}/interrupt/` - Interrupt enrollment
- `POST /api/v1/enrollments/{id}/dropout/` - Drop enrollment
- `POST /api/v1/enrollments/{id}/rejoin/` - Rejoin enrollment
- `GET /api/v1/sop-checklists/` - List SOP checklists
- `GET /api/v1/sop-checklists/{id}/` - Get SOP checklist
- `PUT /api/v1/sop-checklists/{id}/` - Update SOP checklist
- `PATCH /api/v1/sop-checklists/{id}/update_checklist/` - Partial update
- `DELETE /api/v1/sop-checklists/{id}/` - Delete SOP checklist
- `GET /api/v1/status-history/` - List status history

### Finance System

- `GET /api/v1/invoices/` - List invoices
- `POST /api/v1/invoices/` - Create invoice
- `GET /api/v1/invoices/{id}/` - Get invoice
- `PUT /api/v1/invoices/{id}/` - Update invoice
- `DELETE /api/v1/invoices/{id}/` - Delete invoice
- `POST /api/v1/invoices/generate_semester_invoices/` - Generate invoices
- `GET /api/v1/payments/` - List payments
- `POST /api/v1/payments/` - Process payment
- `GET /api/v1/payments/{id}/` - Get payment
- `PUT /api/v1/payments/{id}/` - Update payment
- `DELETE /api/v1/payments/{id}/` - Delete payment
- `GET /api/v1/payments/overdue/` - Get overdue payments

### Exam System

- `GET /api/v1/exams/` - List exams
- `POST /api/v1/exams/` - Create exam
- `GET /api/v1/exams/{id}/` - Get exam
- `PUT /api/v1/exams/{id}/` - Update exam
- `DELETE /api/v1/exams/{id}/` - Delete exam
- `POST /api/v1/exams/{id}/set_paper/` - Set question paper
- `POST /api/v1/exams/{id}/approve_paper/` - Approve question paper
- `GET /api/v1/question-papers/` - List question papers
- `POST /api/v1/question-papers/` - Create question paper
- `GET /api/v1/question-papers/{id}/` - Get question paper
- `PUT /api/v1/question-papers/{id}/` - Update question paper
- `DELETE /api/v1/question-papers/{id}/` - Delete question paper
- `POST /api/v1/question-papers/{id}/review/` - Review question paper
- `GET /api/v1/results/` - List results
- `POST /api/v1/results/` - Create result
- `GET /api/v1/results/{id}/` - Get result
- `PUT /api/v1/results/{id}/` - Update result
- `DELETE /api/v1/results/{id}/` - Delete result
- `POST /api/v1/results/{id}/release/` - Release result
- `GET /api/v1/results/withheld/` - Get withheld results

### Notification System

- `GET /api/v1/notifications/` - List notifications
- `POST /api/v1/notifications/` - Create notification
- `GET /api/v1/notifications/{id}/` - Get notification
- `PUT /api/v1/notifications/{id}/` - Update notification
- `DELETE /api/v1/notifications/{id}/` - Delete notification
- `PATCH /api/v1/notifications/{id}/mark_as_read/` - Mark as read
- `PATCH /api/v1/notifications/mark_all_as_read/` - Mark all as read
- `GET /api/v1/notifications/unread_count/` - Get unread count
- `POST /api/v1/notifications/send_exam_reminder/` - Send exam reminder
- `POST /api/v1/notifications/send_overdue_notifications/` - Send overdue notifications

### HR System

- `GET /api/v1/staff/` - List staff
- `POST /api/v1/staff/` - Create staff
- `GET /api/v1/staff/{id}/` - Get staff
- `PUT /api/v1/staff/{id}/` - Update staff
- `DELETE /api/v1/staff/{id}/` - Delete staff
- `GET /api/v1/trainings/` - List trainings
- `POST /api/v1/trainings/` - Create training
- `GET /api/v1/trainings/{id}/` - Get training
- `PUT /api/v1/trainings/{id}/` - Update training
- `DELETE /api/v1/trainings/{id}/` - Delete training

### Audit System

- `GET /api/v1/audit-logs/` - List audit logs
- `GET /api/v1/audit-logs/{id}/` - Get audit log

## Error Handling

```javascript
// Error handling example
const handleApiError = (error) => {
  if (error.response) {
    // Server responded with error status
    const { status, data } = error.response;
    switch (status) {
      case 400:
        console.error("Bad Request:", data.message);
        break;
      case 401:
        console.error("Unauthorized:", data.message);
        // Redirect to login
        break;
      case 403:
        console.error("Forbidden:", data.message);
        break;
      case 404:
        console.error("Not Found:", data.message);
        break;
      case 500:
        console.error("Server Error:", data.message);
        break;
      default:
        console.error("API Error:", data.message);
    }
  } else if (error.request) {
    // Request was made but no response received
    console.error("Network Error:", error.message);
  } else {
    // Something else happened
    console.error("Error:", error.message);
  }
};
```

## Environment Configuration

### Development Environment

```javascript
// .env.development
REACT_APP_API_BASE_URL=http://localhost:8000/api/v1
REACT_APP_JWT_SECRET=your_jwt_secret_key
```

### Production Environment

```javascript
// .env.production
REACT_APP_API_BASE_URL=https://your-domain.com/api/v1
REACT_APP_JWT_SECRET=your_production_jwt_secret_key
```

## Testing

### API Testing

```javascript
// Example test for API calls
import api from "./services/api";

describe("API Service", () => {
  test("should login successfully", async () => {
    const response = await api.login({
      email: "test@example.com",
      password: "password123",
    });

    expect(response).toHaveProperty("access");
    expect(response).toHaveProperty("refresh");
    expect(response).toHaveProperty("user");
  });

  test("should fetch user data", async () => {
    const response = await api.getCurrentUser();
    expect(response).toHaveProperty("id");
    expect(response).toHaveProperty("email");
  });
});
```

## Deployment

### Building for Production

```bash
# Create production build
npm run build

# Or with yarn
yarn build
```

### Environment Setup

```javascript
// config/env.js
const config = {
  development: {
    API_URL: "http://localhost:8000/api/v1",
    WS_URL: "ws://localhost:8000",
  },
  production: {
    API_URL: process.env.REACT_APP_API_URL,
    WS_URL: process.env.REACT_APP_WS_URL,
  },
};

export default config[process.env.NODE_ENV] || config.development;
```

## Best Practices

### 1. State Management

Use a state management library (Redux, Context API, etc.) to manage application state:

```javascript
// Example with Context API
import React, { createContext, useContext, useReducer } from "react";

const AppContext = createContext();

const initialState = {
  user: null,
  isAuthenticated: false,
  loading: false,
  error: null,
};

const appReducer = (state, action) => {
  switch (action.type) {
    case "LOGIN_START":
      return { ...state, loading: true, error: null };
    case "LOGIN_SUCCESS":
      return {
        ...state,
        user: action.payload.user,
        isAuthenticated: true,
        loading: false,
      };
    case "LOGIN_ERROR":
      return {
        ...state,
        error: action.payload.error,
        loading: false,
      };
    case "LOGOUT":
      return { ...initialState };
    default:
      return state;
  }
};

export const AppProvider = ({ children }) => {
  const [state, dispatch] = useReducer(appReducer, initialState);

  return (
    <AppContext.Provider value={{ state, dispatch }}>
      {children}
    </AppContext.Provider>
  );
};
```

### 2. API Error Handling

```javascript
// Centralized error handling
const handleApiError = (error) => {
  if (error.response) {
    const { status } = error.response;
    switch (status) {
      case 401:
        // Handle unauthorized access
        localStorage.removeItem("access_token");
        window.location.href = "/login";
        break;
      case 403:
        // Handle forbidden access
        break;
      case 404:
        // Handle not found
        break;
      default:
        // Handle other errors
        break;
    }
  }
};
```

### 3. Data Validation

```javascript
// Form validation example
const validateForm = (data) => {
  const errors = {};

  if (!data.email) {
    errors.email = "Email is required";
  }

  if (!data.password || data.password.length < 8) {
    errors.password = "Password must be at least 8 characters";
  }

  return errors;
};
```

## Security Considerations

### 1. Token Storage

```javascript
// Store tokens securely
const setAuthToken = (token) => {
  // Store in memory, not localStorage for sensitive applications
  sessionStorage.setItem("access_token", token);
};

const getAuthToken = () => {
  return sessionStorage.getItem("access_token");
};
```

### 2. Input Sanitization

```javascript
// Sanitize user inputs
const sanitizeInput = (input) => {
  return input.replace(/[<>]/g, "");
};

// Use in forms
const handleInputChange = (e) => {
  const { name, value } = e.target;
  setFormData({
    ...formData,
    [name]: sanitizeInput(value),
  });
};
```

### 3. Content Security Policy

```html
<!-- Add to index.html -->
<meta
  http-equiv="Content-Security-Policy"
  content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline';"
/>
```

## Performance Optimization

### 1. Caching Strategy

```javascript
// Implement caching for better performance
const cache = new Map();

const getCachedData = async (key, fetcher) => {
  if (cache.has(key)) {
    return cache.get(key);
  }

  const data = await fetcher();
  cache.set(key, data);
  return data;
};
```

### 2. Lazy Loading

```javascript
// Code splitting example
const Dashboard = React.lazy(() => import("./components/Dashboard"));

function App() {
  return (
    <div>
      <React.Suspense fallback={<div>Loading...</div>}>
        <Dashboard />
      </React.Suspense>
    </div>
  );
}

export default App;
```

## Conclusion

This guide provides a comprehensive foundation for developing frontend applications that integrate with the InnoIgniter Edu-Core ERP backend. By following the patterns and examples provided, you can build a robust frontend that effectively communicates with the backend API while maintaining security, performance, and user experience best practices.

The key points to remember when developing your frontend:

1. Always use proper authentication with JWT tokens
2. Handle errors gracefully and provide user feedback
3. Implement proper state management for complex applications
4. Use environment variables for different deployment environments
5. Follow security best practices for token storage and data validation
6. Optimize performance with caching and lazy loading
7. Test your API integrations thoroughly

For additional support, refer to the backend API documentation in `docs/api_documentation.md` and consult the project maintainers.
