#!/usr/bin/env python3
"""
MySQL Password Reset Helper for Windows
This script will help you reset your MySQL root password
"""

import subprocess
import os
import time
import pymysql

def check_mysql_workbench():
    """Check if MySQL Workbench is installed"""
    workbench_paths = [
        "C:\\Program Files\\MySQL\\MySQL Workbench 8.0\\MySQLWorkbench.exe",
        "C:\\Program Files\\MySQL\\MySQL Workbench 9.0\\MySQLWorkbench.exe",
        "C:\\Program Files\\MySQL\\MySQL Workbench 9.2\\MySQLWorkbench.exe"
    ]
    
    for path in workbench_paths:
        if os.path.exists(path):
            print(f"✅ MySQL Workbench found at: {path}")
            return path
    
    print("❌ MySQL Workbench not found")
    return None

def create_reset_script():
    """Create a MySQL password reset script"""
    reset_script = """-- MySQL Password Reset Script
-- Save this as reset_password.sql and run it in MySQL

-- Stop the MySQL service first, then start it with --skip-grant-tables
-- This allows you to connect without a password

-- Connect to MySQL and run these commands:

USE mysql;
UPDATE user SET authentication_string='' WHERE user='root';
FLUSH PRIVILEGES;
ALTER USER 'root'@'localhost' IDENTIFIED BY 'newpassword123';
FLUSH PRIVILEGES;

-- Replace 'newpassword123' with your desired password
"""
    
    with open("mysql_password_reset.sql", "w") as f:
        f.write(reset_script)
    
    print("✅ Created mysql_password_reset.sql")
    return True

def provide_reset_instructions():
    """Provide step-by-step instructions for password reset"""
    print("\n" + "="*60)
    print("🔧 MySQL Password Reset Instructions")
    print("="*60)
    
    print("\n📋 Method 1: Using MySQL Workbench (Easiest)")
    print("1. Open MySQL Workbench")
    print("2. Click 'Database' → 'Connect to Database'")
    print("3. Try connecting with:")
    print("   - Hostname: localhost")
    print("   - Port: 3306")
    print("   - Username: root")
    print("   - Password: (leave empty or try common passwords)")
    
    print("\n📋 Method 2: Command Line Reset (Advanced)")
    print("1. Stop MySQL service:")
    print("   - Open Services (services.msc)")
    print("   - Find 'MySQL94' service")
    print("   - Right-click → Stop")
    
    print("\n2. Start MySQL with skip-grant-tables:")
    print("   - Open Command Prompt as Administrator")
    print("   - Navigate to: C:\\Program Files\\MySQL\\MySQL Server 9.4\\bin")
    print("   - Run: mysqld --skip-grant-tables --user=mysql")
    
    print("\n3. In another Command Prompt:")
    print("   - Navigate to: C:\\Program Files\\MySQL\\MySQL Server 9.4\\bin")
    print("   - Run: mysql -u root")
    print("   - Run the commands from mysql_password_reset.sql")
    
    print("\n4. Restart MySQL service normally")
    
    print("\n📋 Method 3: Check Installation Logs")
    print("Look for password in:")
    print("- C:\\ProgramData\\MySQL\\MySQL Server 9.4\\Data\\*.err")
    print("- Windows Event Viewer → Windows Logs → Application")
    
    print("\n💡 Tip: The password might be in your installation notes")
    print("   or the person who installed MySQL might know it.")

def test_new_password(password):
    """Test if a new password works"""
    try:
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password=password,
            charset='utf8mb4',
            connect_timeout=10
        )
        
        print(f"✅ SUCCESS! New password '{password}' works!")
        connection.close()
        return True
        
    except Exception as e:
        print(f"❌ Password '{password}' still doesn't work: {e}")
        return False

def main():
    print("🔍 MySQL Password Reset Helper")
    print("="*40)
    
    # Check for MySQL Workbench
    workbench_path = check_mysql_workbench()
    
    # Create reset script
    create_reset_script()
    
    # Provide instructions
    provide_reset_instructions()
    
    # Ask if user wants to try a new password
    print("\n" + "="*60)
    print("🔐 After resetting, test your new password:")
    
    new_password = input("Enter your new MySQL root password: ").strip()
    
    if new_password:
        print(f"\n🔍 Testing new password: '{new_password}'")
        if test_new_password(new_password):
            # Update the config file
            update_config_file(new_password)
            print("\n🎉 MySQL setup completed!")
            print("Run: python manage.py migrate")
        else:
            print("\n❌ Password still doesn't work. Please check the reset instructions.")
    else:
        print("\n⚠️  No password entered. Please follow the reset instructions above.")

def update_config_file(password):
    """Update the database configuration file"""
    try:
        config_file = "project_manager/database_config.py"
        
        with open(config_file, 'r') as f:
            content = f.read()
        
        # Replace the placeholder password
        content = content.replace("'your_mysql_password_here'", f"'{password}'")
        
        with open(config_file, 'w') as f:
            f.write(content)
        
        print("✅ Database configuration updated automatically!")
        
    except Exception as e:
        print(f"❌ Could not update config file: {e}")

if __name__ == "__main__":
    main()
