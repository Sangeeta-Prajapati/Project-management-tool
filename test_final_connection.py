#!/usr/bin/env python3
"""
Final MySQL Connection Test with Correct Password
"""

import pymysql

def test_connection():
    """Test MySQL connection with the correct password"""
    try:
        print("🔍 Testing MySQL connection with password: 'Sanju@123'...")
        
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password='Sanju@123',
            charset='utf8mb4',
            connect_timeout=10
        )
        
        print("✅ SUCCESS! Connected to MySQL server!")
        
        # Get server version
        with connection.cursor() as cursor:
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"📊 MySQL Version: {version[0]}")
        
        # Check if database exists
        with connection.cursor() as cursor:
            cursor.execute("SHOW DATABASES LIKE 'project_manager_db'")
            if cursor.fetchone():
                print("✅ Database 'project_manager_db' already exists!")
            else:
                print("📝 Creating database 'project_manager_db'...")
                cursor.execute("CREATE DATABASE project_manager_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
                print("✅ Database 'project_manager_db' created successfully!")
        
        connection.close()
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def main():
    print("🎯 Final MySQL Connection Test")
    print("=" * 40)
    
    if test_connection():
        print("\n🎉 MySQL connection successful!")
        print("\n🚀 Next steps:")
        print("1. Run: python manage.py makemigrations")
        print("2. Run: python manage.py migrate")
        print("3. Run: python manage.py runserver")
        print("\n✨ Your Django project is now connected to MySQL!")
    else:
        print("\n❌ MySQL connection failed. Please check:")
        print("- MySQL service is running")
        print("- Password is correct")
        print("- MySQL server is accessible")

if __name__ == "__main__":
    main()
