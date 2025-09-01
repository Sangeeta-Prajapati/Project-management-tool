#!/usr/bin/env python3
"""
MySQL Setup Script for Django Project Manager
This script helps you set up MySQL connection for your Django project.
"""

import os
import sys
import pymysql
from pathlib import Path

def test_mysql_connection(host='localhost', port=3306, user='root', password='', database='project_manager_db'):
    """Test MySQL connection with given parameters"""
    try:
        # Test connection without database first
        connection = pymysql.connect(

            host=host,
          
            port=port,
            user=user,
            password=password,
            charset='utf8mb4'
        )
        
        print("✅ Successfully connected to MySQL server!")
        
        # Test if database exists
        with connection.cursor() as cursor:
            cursor.execute("SHOW DATABASES LIKE %s", (database,))
            if cursor.fetchone():
                print(f"✅ Database '{database}' exists!")
            else:
                print(f"❌ Database '{database}' does not exist.")
                print("Creating database...")
                cursor.execute(f"CREATE DATABASE {database} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
                print(f"✅ Database '{database}' created successfully!")
        
        connection.close()
        return True
        
    except pymysql.Error as e:
        print(f"❌ MySQL connection failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def update_database_config(host, port, user, password, database):
    """Update the database configuration file"""
    config_file = Path("project_manager/database_config.py")
    
    if not config_file.exists():
        print("❌ Database config file not found!")
        return False
    
    try:
        with open(config_file, 'r') as f:
            content = f.read()
        
        # Update the configuration values
        content = content.replace("'localhost'", f"'{host}'")
        content = content.replace("3306", str(port))
        content = content.replace("'root'", f"'{user}'")
        content = content.replace("'your_mysql_password_here'", f"'{password}'")
        content = content.replace("'project_manager_db'", f"'{database}'")
        
        with open(config_file, 'w') as f:
            f.write(content)
        
        print("✅ Database configuration updated successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Failed to update config: {e}")
        return False

def main():
    print("🚀 MySQL Setup for Django Project Manager")
    print("=" * 50)
    
    # Get MySQL connection details
    print("\nPlease enter your MySQL connection details:")
    host = input("Host (default: localhost): ").strip() or 'localhost'
    port = input("Port (default: 3306): ").strip() or '3306'
    user = input("Username (default: root): ").strip() or 'root'
    password = input("Password: ").strip()
    database = input("Database name (default: project_manager_db): ").strip() or 'project_manager_db'
    
    print(f"\nTesting connection to {host}:{port}...")
    
    if test_mysql_connection(host, int(port), user, password, database):
        print("\nUpdating database configuration...")
        if update_database_config(host, int(port), user, password, database):
            print("\n🎉 MySQL setup completed successfully!")
            print("\nNext steps:")
            print("1. Run: python manage.py makemigrations")
            print("2. Run: python manage.py migrate")
            print("3. Run: python manage.py runserver")
        else:
            print("\n❌ Failed to update configuration. Please check the file manually.")
    else:
        print("\n❌ MySQL connection failed. Please check your credentials and try again.")

if __name__ == "__main__":
    main()
