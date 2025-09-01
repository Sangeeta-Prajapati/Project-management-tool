#!/usr/bin/env python3
"""
Check MySQL Data Script
This script will show you what data is currently in your MySQL database
"""

import pymysql
from django.core.management import execute_from_command_line
import os
import sys

def check_mysql_data():
    """Check data in MySQL database directly"""
    try:
        print("🔍 Checking MySQL Database Data")
        print("=" * 40)
        
        # Connect to MySQL
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password='Sanju@123',
            database='project_manager_db',
            charset='utf8mb4'
        )
        
        print("✅ Connected to MySQL database!")
        
        with connection.cursor() as cursor:
            # Show all tables
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            
            print(f"\n📊 Found {len(tables)} tables:")
            for table in tables:
                print(f"   - {table[0]}")
            
            # Check each table for data
            for table in tables:
                table_name = table[0]
                print(f"\n📋 Table: {table_name}")
                print("-" * 30)
                
                # Count rows
                cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
                count = cursor.fetchone()[0]
                print(f"   Total rows: {count}")
                
                # Show sample data (first 3 rows)
                if count > 0:
                    cursor.execute(f"SELECT * FROM {table_name} LIMIT 3")
                    rows = cursor.fetchall()
                    
                    # Get column names
                    cursor.execute(f"DESCRIBE {table_name}")
                    columns = [col[0] for col in cursor.fetchall()]
                    
                    print(f"   Columns: {', '.join(columns)}")
                    print("   Sample data:")
                    
                    for i, row in enumerate(rows, 1):
                        print(f"     Row {i}: {row}")
                else:
                    print("   No data in this table")
        
        connection.close()
        
    except Exception as e:
        print(f"❌ Error checking MySQL data: {e}")

def check_django_data():
    """Check data using Django ORM"""
    try:
        print("\n🐍 Checking Django ORM Data")
        print("=" * 40)
        
        # Set up Django environment
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project_manager.settings')
        
        import django
        django.setup()
        
        # Import your models
        from tasks.models import Project, Task
        from django.contrib.auth.models import User
        
        # Check Users
        users = User.objects.all()
        print(f"👥 Users: {users.count()}")
        for user in users:
            print(f"   - {user.username} ({user.email})")
        
        # Check Projects
        projects = Project.objects.all()
        print(f"\n📁 Projects: {projects.count()}")
        for project in projects:
            print(f"   - {project.name} (Status: {project.status}, Priority: {project.priority})")
        
        # Check Tasks
        tasks = Task.objects.all()
        print(f"\n✅ Tasks: {tasks.count()}")
        for task in tasks:
            print(f"   - {task.title} (Status: {task.status}, Project: {task.project.name})")
        
    except Exception as e:
        print(f"❌ Error checking Django data: {e}")

def main():
    print("🔍 Data Verification Script for Django + MySQL")
    print("=" * 50)
    
    # Check MySQL data directly
    check_mysql_data()
    
    # Check Django ORM data
    check_django_data()
    
    print("\n" + "=" * 50)
    print("💡 Tips to verify data is saving:")
    print("1. Create a new project/task through your frontend")
    print("2. Run this script again to see the new data")
    print("3. Check Django admin at: http://127.0.0.1:8000/admin/")
    print("4. Use Django shell: python manage.py shell")

if __name__ == "__main__":
    main()
