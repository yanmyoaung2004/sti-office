#!/usr/bin/env python
"""
Database seeder script for the STI application.
Updated to handle the relational Role model architecture.
"""

import os
import sys
import django
import random

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from apps.users.models import Department, Role, RolePermission
from core.constants import USER_ROLES, DEPARTMENT_NAMES

User = get_user_model()

def create_roles():
    """Create the master Role objects first."""
    print("Populating Roles...")
    roles_dict = {}
    for role_slug, role_name in USER_ROLES:
        role, created = Role.objects.get_or_create(
            slug=role_slug,
            defaults={'name': role_name}
        )
        roles_dict[role_slug] = role
        status = "Created" if created else "Already exists"
        print(f"[{status}] Role: {role_name}")
    return roles_dict

def create_departments():
    """Create sample departments."""
    print("\nPopulating Departments...")
    departments = []
    for dept_code, dept_name in DEPARTMENT_NAMES:
        dept, created = Department.objects.get_or_create(
            name=dept_code,
            defaults={'name': dept_code}
        )
        departments.append(dept)
        status = "Created" if created else "Already exists"
        print(f"[{status}] Dept: {dept_name}")
    return departments

def create_role_permissions(roles_dict):
    """Link permissions to Role objects."""
    print("\nPopulating Role Permissions...")
    modules = ['users', 'students', 'finance', 'exams', 'hr']
    actions = ['view', 'create', 'update', 'delete', 'approve']
    
    count = 0
    for role_slug, role_obj in roles_dict.items():
        for module in modules:
            # Logic: Admins get all, staff get limited (example logic)
            selected_actions = actions if role_slug == 'admin' else ['view']
            
            for action in selected_actions:
                perm, created = RolePermission.objects.get_or_create(
                    role=role_obj,
                    module=module,
                    action=action
                )
                if created:
                    count += 1
    print(f"Total permissions synced: {count}")

def create_users(roles_dict, departments):
    """Create users with ForeignKey relationships."""
    print("\nPopulating Users...")
    
    users_data = [
        {
            'username': 'admin_user',
            'email': 'admin@gmail.com',
            'password': 'admin',
            'first_name': 'System',
            'last_name': 'Administrator',
            'role_slug': 'admin',
        },
        {
            'username': 'staff_user',
            'email': 'staff@gmail.com',
            'password': 'staff',
            'first_name': 'Basic',
            'last_name': 'Staff',
            'role_slug': 'staff',
        }
    ]

    for data in users_data:
        role_obj = roles_dict.get(data['role_slug'])
        if not role_obj:
            print(f"Skipping {data['email']}: Role {data['role_slug']} not found.")
            continue

        user, created = User.objects.get_or_create(
            email=data['email'],
            defaults={
                'username': data['username'],
                'first_name': data['first_name'],
                'last_name': data['last_name'],
                'role': role_obj,
                'department': random.choice(departments) if departments else None
            }
        )
        
        if created:
            user.set_password(data['password'])
            user.save()
            print(f"Created user: {user.email}")
        else:
            print(f"User {user.email} already exists.")

def main():
    print("Starting Seeder...")
    try:
        roles = create_roles()
        depts = create_departments()
        create_role_permissions(roles)
        create_users(roles, depts)
        print("\nSeeding Success!")
    except Exception as e:
        print(f"\nFATAL ERROR: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()