#!/usr/bin/env python3
"""
Simple MySQL Connection Test Script
This script will try to connect to MySQL with common default settings
"""

import pymysql
import subprocess
import os
import sys

def check_mysql_service():
    """Check if MySQL service is running"""
    try:
        # Try to start MySQL service if it's not running
        result = subprocess.run(['net', 'start', 'MySQL80'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ MySQL service started successfully!")
            return True
        else:
            print("⚠️  Could not start MySQL service automatically")
            return False
    except Exception as e:
        print(f"⚠️  Could not check MySQL service: {e}")
        return False

def test_mysql_connection(host='localhost', port=3306, user='root', password=''):
    """Test MySQL connection with given parameters"""
    try:
        print(f"🔍 Testing connection to {host}:{port} with user '{user}'...")
        
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            charset='utf8mb4',
            connect_timeout=10
        )
        
        print("✅ Successfully connected to MySQL server!")
        
        # Get server version
        with connection.cursor() as cursor:
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"📊 MySQL Version: {version[0]}")
        
        connection.close()
        return True
        
    except pymysql.Error as e:
        error_code = e.args[0]
        if error_code == 1045:  # Access denied
            print(f"❌ Access denied for user '{user}'. Wrong password or user doesn't exist.")
        elif error_code == 2003:  # Can't connect to server
            print(f"❌ Can't connect to MySQL server at {host}:{port}")
            print("   Make sure MySQL service is running.")
        elif error_code == 1049:  # Unknown database
            print(f"❌ Database doesn't exist, but connection to server successful!")
            return True
        else:
            print(f"❌ MySQL Error {error_code}: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def try_common_passwords():
    """Try common default passwords"""
    common_passwords = [
        '',  # No password
        'root',
        'password',
        'admin',
        '123456',
        'mysql',
        'root123',
        'admin123'
    ]
    
    print("\n🔐 Trying common default passwords...")
    
    for password in common_passwords:
        if test_mysql_connection(password=password):
            print(f"\n🎉 Success! Found working password: '{password}'")
            return password
    
    print("\n❌ None of the common passwords worked.")
    return None

def main():
    print("🔍 MySQL Connection Test for Django Project Manager")
    print("=" * 60)
    
    # Check if MySQL service is running
    print("\n1. Checking MySQL service...")
    if not check_mysql_service():
        print("⚠️  Please start MySQL service manually:")
        print("   - Open Services (services.msc)")
        print("   - Find 'MySQL80' or 'MySQL' service")
        print("   - Right-click and select 'Start'")
        print("   - Or run: net start MySQL80")
        input("\nPress Enter after starting MySQL service...")
    
    # Try connection with no password first
    print("\n2. Testing connection with no password...")
    if test_mysql_connection():
        print("\n🎉 MySQL is accessible with no password!")
        return
    
    # Try common passwords
    working_password = try_common_passwords()
    
    if working_password is not None:
        print(f"\n✅ Connection successful with password: '{working_password}'")
        print("\n📝 Update your database_config.py with:")
        print(f"   PASSWORD: '{working_password}'")
        
        # Update the config file automatically
        update_config_file(working_password)
        
    else:
        print("\n❌ Could not connect to MySQL with any common settings.")
        print("\n🔧 Manual setup required:")
        print("1. Find your MySQL root password")
        print("2. Edit project_manager/database_config.py")
        print("3. Update the PASSWORD field")
        print("4. Run: python manage.py migrate")

def update_config_file(password):
    """Update the database configuration file with the working password"""
    try:
        config_file = "project_manager/database_config.py"
        
        with open(config_file, 'r') as f:
            content = f.read()
        
        # Replace the placeholder password
        content = content.replace("'your_mysql_password_here'", f"'{password}'")
        
        with open(config_file, 'w') as f:
            f.write(content)
        
        print("✅ Database configuration updated automatically!")
        print("\n🚀 Next steps:")
        print("1. Run: python manage.py makemigrations")
        print("2. Run: python manage.py migrate")
        print("3. Run: python manage.py runserver")
        
    except Exception as e:
        print(f"❌ Could not update config file: {e}")
        print("Please update project_manager/database_config.py manually")

if __name__ == "__main__":
    main()
