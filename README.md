# InnoIgniter Edu-Core ERP System

[![Django](https://img.shields.io/badge/Django-6.0.4-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![DRF](https://img.shields.io/badge/DRF-REST-brightgreen.svg)](https://www.django-rest-framework.org/)
[![JWT](https://img.shields.io/badge/Authentication-JWT-red.svg)](https://jwt.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive, enterprise-grade Education Resource Planning (ERP) system built with Django REST Framework. Designed for modern educational institutions to manage student lifecycle, academics, finance, HR, and CRM operations through a unified platform with robust JWT-based authentication and role-based access control.

## 📋 Overview

**InnoIgniter Edu-Core ERP** is a full-featured school management system that streamlines administrative operations across multiple departments. The system provides:

- **Authentication & Security**: JWT-based authentication with token refresh and RBAC
- **Student Lifecycle Management**: From enquiry to graduation
- **Academic Operations**: Majors, subjects, intakes, and exams
- **Financial Management**: Invoicing, payments, and overdue tracking
- **Human Resources**: Staff management and training modules
- **Audit Trail**: Comprehensive logging of all system activities
- **Notification System**: Automated reminders and alerts

## 🚀 Features

### Core Modules

#### 1. **Authentication & Users**

- JWT token-based authentication with access/refresh tokens
- Role-based access control (Admin, Staff)
- User registration and profile management
- Secure password hashing and validation
- Department-based user organization

#### 2. **CRM & Enquiries**

- Lead capture and tracking
- Status management (New → Contacted → Follow-up → Converted → Lost)
- Enquiry-to-student conversion workflow
- Follow-up date tracking

#### 3. **Academic Management**

- **Majors**: Define academic programs with duration and semester structure
- **Subjects**: Course catalog with credit hours and semester mapping
- **Intakes**: Manage enrollment periods (Plan → Open → Active → Closed)
- **Academic Events**: Schedule lectures, exams, and holidays

#### 4. **Student Lifecycle**

- **Students**: Complete student profiles with NRC and parent information
- **Enrollments**: Track student enrollment across intakes and semesters
- **SOP Checklist**: Contract signing, ID card issuance, presence verification
- **Status History**: Audit trail of status changes with reason codes
- **Promotion Workflow**: Semester advancement with payment validation

#### 5. **Finance System**

- **Invoices**: Generate tuition and exam invoices per semester
- **Payments**: Process payments with multiple methods (Cash, Bank, Card)
- **Auto-activation**: Automatic enrollment activation upon first payment
- **Overdue Tracking**: Identify unpaid and partially paid invoices
- **Result Release Control**: Withhold results for unpaid invoices

#### 6. **Examination System**

- **Exams**: Plan and schedule exams per intake and subject
- **Question Papers**: Submit, review, and approve exam papers
- **Results**: Generate, release, and withhold results
- **Finance Integration**: Automatic result withholding for unpaid fees

#### 7. **Notifications**

- User-specific notifications with read/unread tracking
- Bulk operations (mark all as read)
- Automated exam reminders
- Overdue payment alerts

#### 8. **Human Resources**

- **Staff Management**: Employee records with department assignment
- **Training**: Track staff training programs and completion

#### 9. **Audit System**

- Comprehensive activity logging
- Track user actions (CREATE, UPDATE, DELETE)
- Record IP addresses and user agents
- Model-level change tracking

## 🏗️ Architecture

### Technology Stack

**Backend Framework**: Django 6.0.4  
**API Framework**: Django REST Framework  
**Database**: SQLite (development) / PostgreSQL (production-ready)  
**Authentication**: JWT (Simple JWT)  
**Caching**: Redis  
**Frontend**: RESTful API (consumable by React, Vue, Angular, or mobile apps)

### Project Structure

```
Edu-Core-ERP/
├── config/                 # Django project settings
│   ├── settings.py        # Application configuration
│   ├── urls.py            # Root URL configuration
│   ├── asgi.py
│   └── wsgi.py
├── api/                   # API routing
│   ├── router.py          # ViewSet router
│   └── urls.py
├── core/                  # Core functionality
│   ├── models.py          # Base models (BaseIDModel)
│   ├── permissions.py     # Custom permissions (RolePermission)
│   ├── exceptions.py      # Custom exception handler
│   └── constants.py       # Global enums and constants
├── apps/                  # Django applications
│   ├── users/            # User management & authentication
│   ├── crm/              # Enquiry management
│   ├── academics/        # Majors & subjects
│   ├── intake/           # Intake & academic events
│   ├── students/         # Student lifecycle
│   ├── finance/          # Invoices & payments
│   ├── exams/            # Exams & results
│   ├── notifications/    # Notification system
│   ├── hr/               # Staff & training
│   └── audit/            # Audit logging
├── tests/                # Test suite
│   ├── test_auth_system.py
│   └── README.md
├── docs/                 # Documentation
│   ├── api_documentation.md
│   ├── auth_v2.md
│   └── instruction.md
├── scripts/              # Utility scripts
├── manage.py             # Django management utility
└── db.sqlite3            # SQLite database
```

### Design Patterns

- **RESTful API**: Resource-oriented architecture with consistent endpoints
- **ViewSets**: DRF ViewSets for CRUD operations
- **Custom Base Model**: UUID-based IDs with prefix (e.g., STU-, INV-)
- **Middleware**: Role-based permission checking
- **Exception Handling**: Standardized error responses
- **Service Layer**: Business logic separation (e.g., notification services)

## 🔐 Authentication & Security

### JWT Configuration

```python
ACCESS_TOKEN_LIFETIME: 15 minutes
REFRESH_TOKEN_LIFETIME: 7 days
ROTATE_REFRESH_TOKENS: True
BLACKLIST_AFTER_ROTATION: True
```

### Role-Based Access Control (RBAC)

| Role  | Description                    |
| ----- | ------------------------------ |
| Admin | Full system access             |
| Staff | Department-specific operations |

### Security Features

- Password hashing with Django's built-in hashers
- SQL injection prevention via ORM
- XSS protection through Django templates
- CSRF protection
- CORS configuration for frontend integration
- Rate limiting (100 req/min authenticated, 10 req/min unauthenticated)

## 🚦 API Endpoints

### Authentication

- `POST /api/v1/users/login/` - Login and receive JWT tokens
- `POST /api/v1/users/register/` - Register new user
- `POST /api/v1/users/refresh/` - Refresh access token
- `GET /api/v1/users/me/` - Get current user profile

### Users & Departments

- `GET/POST /api/v1/users/` - List/Create users
- `GET/PUT/DELETE /api/v1/users/{id}/` - User detail operations
- `GET/POST /api/v1/departments/` - Department management

### CRM

- `GET/POST /api/v1/enquiries/` - Enquiry management
- `POST /api/v1/enquiries/{id}/convert_to_student/` - Convert to student

### Academics

- `GET/POST /api/v1/majors/` - Major management
- `GET/POST /api/v1/subjects/` - Subject management
- `GET/POST /api/v1/intakes/` - Intake management
- `POST /api/v1/intakes/{id}/open_intake/` - Open intake
- `POST /api/v1/intakes/{id}/close_intake/` - Close intake
- `GET/POST /api/v1/academic-events/` - Academic events

### Student Lifecycle

- `GET/POST /api/v1/students/` - Student management
- `GET/POST /api/v1/enrollments/` - Enrollment management
- `POST /api/v1/enrollments/{id}/activate/` - Activate enrollment
- `POST /api/v1/enrollments/{id}/promote/` - Promote semester
- `POST /api/v1/enrollments/{id}/interrupt/` - Interrupt enrollment
- `POST /api/v1/enrollments/{id}/dropout/` - Drop enrollment
- `POST /api/v1/enrollments/{id}/rejoin/` - Rejoin after interruption
- `GET/PUT /api/v1/sop-checklists/` - SOP checklist management
- `GET /api/v1/status-history/` - Status change history

### Finance

- `GET/POST /api/v1/invoices/` - Invoice management
- `POST /api/v1/invoices/generate_semester_invoices/` - Bulk generation
- `GET/POST /api/v1/payments/` - Payment processing
- `GET /api/v1/payments/overdue/` - Overdue invoices

### Exams

- `GET/POST /api/v1/exams/` - Exam management
- `POST /api/v1/exams/{id}/set_paper/` - Set question paper
- `POST /api/v1/exams/{id}/approve_paper/` - Approve paper
- `GET/POST /api/v1/question-papers/` - Question paper management
- `POST /api/v1/question-papers/{id}/review/` - Review paper
- `GET/POST /api/v1/results/` - Result management
- `POST /api/v1/results/{id}/release/` - Release result
- `GET /api/v1/results/withheld/` - Withheld results

### Notifications

- `GET /api/v1/notifications/` - List notifications
- `PATCH /api/v1/notifications/{id}/mark_as_read/` - Mark as read
- `PATCH /api/v1/notifications/mark_all_as_read/` - Mark all as read
- `GET /api/v1/notifications/unread_count/` - Unread count
- `POST /api/v1/notifications/send_exam_reminder/` - Send reminders
- `POST /api/v1/notifications/send_overdue_notifications/` - Send overdue alerts

### HR

- `GET/POST /api/v1/staff/` - Staff management
- `GET/POST /api/v1/trainings/` - Training management

### Audit

- `GET /api/v1/audit-logs/` - Audit log listing

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- pip (Python package manager)
- Virtual environment (recommended)

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd dev
   ```

2. **Create and activate virtual environment**

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   Or install core packages:

   ```bash
   pip install django djangorestframework djangorestframework-simplejwt django-cors-headers django-redis
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create superuser (optional)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - API: http://localhost:8000/api/v1/
   - Admin: http://localhost:8000/admin/
   - API Docs: See `docs/api_documentation.md`

## 🧪 Testing

### Run Test Suite

```bash
# Install test dependencies
pip install pytest httpx pytest-cov

# Run all tests
pytest tests/test_auth_system.py -v

# Run specific test class
pytest tests/test_auth_system.py::TestJWTAuthSystem::test_user_registration_and_login -v

# Run with coverage
pytest tests/test_auth_system.py --cov=. --cov-report=html
```

### Test Categories

- **Happy Path**: Registration, login, RBAC enforcement
- **Security**: Authentication failure, authorization, token tampering
- **Edge Cases**: Malformed input, concurrency, routing
- **Password Hashing**: Verify secure password storage

## 📊 Database Schema

### Key Models

**BaseIDModel** (Abstract)

- `id`: CharField (20) - Custom ID with prefix
- `created_at`: DateTimeField
- `updated_at`: DateTimeField (auto_now)

**User** (Extended from Django AbstractUser)

- `username`, `email`, `password`
- `role`: Choices (admin, staff)
- `department`: ForeignKey
- `is_active`

**Enquiry**

- `name`, `phone`, `email`
- `interested_major`: ForeignKey
- `status`: Choices (NEW, CONTACTED, FOLLOW_UP, CONVERTED, LOST)
- `follow_up_date`, `notes`

**Student**

- `full_name`, `nrc` (unique), `email`, `phone`
- `parent_name`, `parent_phone`

**Enrollment**

- `student`: ForeignKey
- `intake`: ForeignKey
- `current_semester`: Integer (default: 1)
- `status`: Choices (REG, ACT, INT, DRP, GRD)

**Invoice**

- `enrollment`: ForeignKey
- `semester_index`, `category` (TUITION, EXAM)
- `amount_due`, `amount_paid`, `status`
- `due_date`

**Payment**

- `invoice`: ForeignKey
- `amount`, `method` (cash, bank, card)
- `reference_number` (unique)
- `processed_by`: ForeignKey (User)

**Exam**

- `intake`: ForeignKey
- `subject`: ForeignKey
- `exam_date`, `status` (PLANNED, PAPER_SET, APPROVED, COMPLETED)

**Result**

- `enrollment`: ForeignKey
- `subject`: ForeignKey
- `marks`, `grade`, `status` (GENERATED, WITHHELD, RELEASED)
- `published_at`

## ⚙️ Configuration

### Environment Variables (Production)

```python
# config/settings.py

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
DEBUG = os.environ.get('DJANGO_DEBUG', 'False') == 'True'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '').split(',')

# Database (PostgreSQL)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT', '5432'),
    }
}

# Redis
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL', 'redis://127.0.0.1:6379/1'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# CORS
CORS_ALLOWED_ORIGINS = [
    "https://your-frontend-domain.com",
]
```

## 🔧 Development

### Useful Management Commands

```bash
# Run migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Run development server
python manage.py runserver

# Access Django admin
python manage.py createsuperuser

# Shell for debugging
python manage.py shell

# Run tests with specific pattern
pytest tests/ -k "auth" -v
```

### Code Style

- Follow PEP 8 guidelines
- Use Django best practices
- Write docstrings for all functions and classes
- Keep functions small and focused
- Use Django ORM instead of raw SQL

## 📝 API Documentation

Comprehensive API documentation is available in `docs/api_documentation.md`, including:

- Complete endpoint reference
- Request/response examples
- Authentication details
- Error codes
- Workflow examples
- Pagination and filtering

## 🛡️ Security Best Practices

1. **Never commit secrets**: Use environment variables
2. **Keep dependencies updated**: Regular security updates
3. **Use HTTPS**: Always in production
4. **Validate input**: Django forms and serializers
5. **Limit permissions**: Principle of least privilege
6. **Audit logs**: Monitor all critical actions
7. **Backup regularly**: Database and file backups
8. **Rate limiting**: Prevent abuse
9. **CORS configuration**: Restrict origins
10. **Session security**: Secure cookies and tokens

## 🌐 Deployment

### Production Checklist

- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use PostgreSQL database
- [ ] Set up Redis for caching
- [ ] Configure HTTPS (SSL/TLS)
- [ ] Set up proper logging
- [ ] Configure email backend
- [ ] Set up monitoring (Sentry, New Relic)
- [ ] Configure backup strategy
- [ ] Set up CI/CD pipeline
- [ ] Load testing and optimization

### WSGI/ASGI

```python
# config/asgi.py (for async support)
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
application = get_asgi_application()
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

### Code Review Process

- All PRs require review
- Tests must pass
- Code must follow project style
- Documentation must be updated

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Django and Django REST Framework communities
- Contributors and maintainers
- Educational institutions using this system

## 📞 Support

For issues, questions, or contributions:

- **Issues**: [GitHub Issues](https://github.com/yanmyoaung2004/sti-office/issues)
- **Documentation**: `docs/` directory
- **API Docs**: `docs/api_documentation.md`

## 📈 Roadmap

### Future Enhancements

- [ ] Mobile application (React Native)
- [ ] Advanced analytics dashboard
- [ ] Library management module
- [ ] Hostel management
- [ ] Transport management
- [ ] Online examination system
- [ ] Parent portal
- [ ] AI-powered insights
- [ ] Multi-tenant support
- [ ] GraphQL API

## 📞 Contact

**Project Maintainer**: Yan Myo Aung  
**Email**: ymyo44277@gmail.com  
**Website**: https://www.linkedin.com/in/yan-myo-aung-897a0638b/

---

**Last Updated**: April 2026  
**Version**: 1.0.0  
**Built with**: ❤️ Django, DRF, Python
