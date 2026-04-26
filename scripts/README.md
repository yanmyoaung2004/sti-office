# Database Seeder Script

## Overview

This seeder script creates sample data for testing the authentication system. It creates:

1. Departments
2. Role permissions
3. Sample users (admin and staff)

## How to Use

To run the seeder script:

```bash
python scripts/seeder.py
```

## What the Script Does

### Departments

Creates sample departments:

- Admin
- HR
- Finance
- Exam
- Planning

### Role Permissions

Creates role-based permissions for:

- Admin role: Permissions for users, students, finance, exams, and hr modules
- Staff role: Permissions for users, students, finance, exams, and hr modules

Each role gets permissions for actions: view, create, update, delete, approve

### Sample Users

Creates sample users:

- Admin user
- Two staff users

## Running the Script

1. Make sure Django is properly configured
2. Run the seeder script:

   ```bash
   python scripts/seeder.py
   ```

3. The script will:
   - Create departments if they don't exist
   - Create role permissions if they don't exist
   - Create sample users if they don't exist

## Notes

- The script is safe to run multiple times - it won't create duplicates
