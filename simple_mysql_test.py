#!/usr/bin/env python3
"""
Simple MySQL Connection Test
"""

import pymysql

def test_connection(password):
    """Test MySQL connection with given password"""
    try:
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password=password,
            charset='utf8mb4',
            connect_timeout=10
        )
        
        print(f"✅ SUCCESS! Password: '{password}'")
        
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
            print(f"❌ Access denied with password: '{password}'")
        elif error_code == 2003:  # Can't connect to server
            print(f"❌ Can't connect to MySQL server")
        else:
            print(f"❌ Error {error_code}: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error with '{password}': {e}")
        return False

def main():
    print("🔍 Testing MySQL Connection with Common Passwords")
    print("=" * 50)
    
    # Common passwords to try
    passwords = [
        '',  # No password
        'root',
        'password',
        'admin',
        '123456',
        'mysql',
        'root123',
        'admin123',
        '12345678',
        'qwerty',
        'letmein',
        'welcome',
        'monkey',
        'dragon',
        'master',
        'football',
        'baseball',
        'whatever',
        'trustno1',
        'butterfly'
    ]
    
    working_password = None
    
    for password in passwords:
        print(f"\n🔐 Testing password: '{password if password else '(empty)'}'")
        if test_connection(password):
            working_password = password
            break
    
    if working_password is not None:
        print(f"\n🎉 SUCCESS! Working password found: '{working_password}'")
        
        # Update the config file
        update_config_file(working_password)
        
        print("\n🚀 Next steps:")
        print("1. Run: python manage.py makemigrations")
        print("2. Run: python manage.py migrate")
        print("3. Run: python manage.py runserver")
        
    else:
        print("\n❌ No working password found.")
        print("\n🔧 You need to:")
        print("1. Find your MySQL root password")
        print("2. Edit project_manager/database_config.py manually")
        print("3. Update the PASSWORD field")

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
