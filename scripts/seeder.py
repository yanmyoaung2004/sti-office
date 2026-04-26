#!/usr/bin/env python
"""
Database seeder script for the STI application.
This script creates sample data for testing the authentication system.
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from apps.users.models import Department, RolePermission
from core.constants import USER_ROLES, DEPARTMENT_NAMES
import random

User = get_user_model()


def create_departments():
    """Create sample departments"""
    print("Creating departments...")
    
    departments_created = 0
    for dept_code, dept_name in DEPARTMENT_NAMES:
        dept, created = Department.objects.get_or_create(
            name=dept_code,
            defaults={'name': dept_code}
        )
        if created:
            departments_created += 1
            print(f"Created department: {dept_name}")
        else:
            print(f"Department {dept_name} already exists")
    
    print(f"Created {departments_created} departments")
    return departments_created


def create_role_permissions():
    """Create sample role permissions"""
    print("Creating role permissions...")
    
    role_permissions_created = 0
    for role_code, role_name in USER_ROLES:
        # Create some sample permissions for each role
        modules = ['users', 'students', 'finance', 'exams', 'hr']
        actions = ['view', 'create', 'update', 'delete', 'approve']
        
        for module in modules:
            for action in actions:
                # Check if permission already exists
                existing = RolePermission.objects.filter(
                    role=role_code,
                    module=module,
                    action=action
                ).exists()
                
                if not existing:
                    RolePermission.objects.create(
                        role=role_code,
                        module=module,
                        action=action
                    )
                    role_permissions_created += 1
                    print(f"Created role permission: {role_code} - {module} - {action}")
                else:
                    print(f"Role permission {role_code} - {module} - {action} already exists")
    
    print(f"Created {role_permissions_created} role permissions")
    return role_permissions_created


def create_users():
    """Create sample users"""
    print("Creating users...")
    
    # Get existing departments
    departments = list(Department.objects.all())
    
    # Sample user data
    users_data = [
        {
            'username': 'admin',
            'email': 'admin@example.com',
            'password': 'Admin123!',
            'first_name': 'Admin',
            'last_name': 'User',
            'role': 'admin',
            'department': random.choice(departments) if departments else None
        },
        {
            'username': 'staff1',
            'email': 'staff1@example.com',
            'password': 'Staff123!',
            'first_name': 'Staff',
            'last_name': 'Member 1',
            'role': 'staff',
            'department': random.choice(departments) if departments else None
        },
        {
            'username': 'staff2',
            'email': 'staff2@example.com',
            'password': 'Staff123!',
            'first_name': 'Staff',
            'last_name': 'Member 2',
            'role': 'staff',
            'department': random.choice(departments) if departments else None
        }
    ]
    
    users_created = 0
    for user_data in users_data:
        # Check if user already exists
        if not User.objects.filter(email=user_data['email']).exists():
            # Create user without the role parameter first
            user = User.objects.create_user(
                username=user_data['username'],
                email=user_data['email'],
                password=user_data['password'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name']
            )
            # Then set the role and department
            user.role = user_data['role']
            if user_data['department']:
                user.department = user_data['department']
            user.save()
            
            users_created += 1
            print(f"Created user: {user_data['email']}")
        else:
            print(f"User {user_data['email']} already exists")
    
    print(f"Created {users_created} users")
    return users_created


def main():
    """Main function to run the seeder"""
    print("Starting database seeding...")
    
    try:
        # Create departments
        departments_count = create_departments()
        
        # Create role permissions
        permissions_count = create_role_permissions()
        
        # Create users
        users_count = create_users()
        
        print(f"\nSeeding completed:")
        print(f"- {departments_count} departments created")
        print(f"- {permissions_count} role permissions created")
        print(f"- {users_count} users created")
        
    except Exception as e:
        print(f"Error during seeding: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()