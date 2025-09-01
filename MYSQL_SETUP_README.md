# MySQL Setup Guide for Django Project Manager

This guide will help you connect your Django project management tool to MySQL while preserving all your frontend functionality.

## Prerequisites

1. **MySQL Server** - Make sure MySQL is installed and running on your system
2. **Python 3.8+** - Your Django project should already have this
3. **MySQL Client Tools** (optional but recommended)

## Step-by-Step Setup

### 1. Install Required Python Packages

```bash
pip install -r requirements.txt
```

### 2. Create MySQL Database

You can create the database using any of these methods:

#### Option A: Using MySQL Workbench
1. Open MySQL Workbench
2. Connect to your MySQL server
3. Create a new database named `project_manager_db`
4. Set character set to `utf8mb4` and collation to `utf8mb4_unicode_ci`

#### Option B: Using phpMyAdmin
1. Open phpMyAdmin in your browser
2. Click "New" on the left sidebar
3. Enter database name: `project_manager_db`
4. Select collation: `utf8mb4_unicode_ci`
5. Click "Create"

#### Option C: Using Command Line (if MySQL is in PATH)
```bash
mysql -u root -p -e "CREATE DATABASE project_manager_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### 3. Configure Database Connection

#### Automatic Setup (Recommended)
Run the setup script:
```bash
python setup_mysql.py
```

This script will:
- Test your MySQL connection
- Create the database if it doesn't exist
- Update your configuration files automatically

#### Manual Setup
1. Edit `project_manager/database_config.py`
2. Update the following values:
   - `USER`: Your MySQL username (usually 'root')
   - `PASSWORD`: Your MySQL password
   - `HOST`: MySQL server host (usually 'localhost')
   - `PORT`: MySQL port (usually 3306)
   - `NAME`: Database name (usually 'project_manager_db')

### 4. Test the Connection

Run the setup script to test your connection:
```bash
python setup_mysql.py
```

### 5. Migrate Your Database

Once the connection is working, migrate your existing data:

```bash
# Create new migrations for MySQL
python manage.py makemigrations

# Apply migrations to MySQL database
python manage.py migrate

# Create a superuser (if you don't have one)
python manage.py createsuperuser
```

### 6. Test Your Application

```bash
python manage.py runserver
```

Visit your application in the browser to ensure everything is working correctly.

## Troubleshooting

### Common Issues

#### 1. "Access denied for user"
- Check your MySQL username and password
- Ensure the user has privileges on the database
- Try connecting with MySQL Workbench or phpMyAdmin first

#### 2. "Can't connect to MySQL server"
- Make sure MySQL service is running
- Check if the port (3306) is correct
- Verify the host address

#### 3. "Unknown database"
- Make sure the database exists
- Check the database name spelling
- Ensure the user has access to the database

#### 4. PyMySQL Installation Issues
If you have problems with PyMySQL, try:
```bash
pip uninstall PyMySQL
pip install PyMySQL --force-reinstall
```

### Database Privileges

If you're using the root user, you should be fine. If using a different user, ensure they have these privileges:

```sql
GRANT ALL PRIVILEGES ON project_manager_db.* TO 'your_username'@'localhost';
FLUSH PRIVILEGES;
```

## Environment Variables (Optional)

For production environments, you can use environment variables. Uncomment the relevant section in `database_config.py` and set:

```bash
export DB_NAME=project_manager_db
export DB_USER=your_username
export DB_PASSWORD=your_password
export DB_HOST=localhost
export DB_PORT=3306
```

## Backup Your Data

Before switching to MySQL, backup your SQLite data:

```bash
# Export data from SQLite
python manage.py dumpdata > backup_data.json

# After MySQL setup, you can import this data
python manage.py loaddata backup_data.json
```

## What Happens to Your Frontend?

**Nothing changes!** Your frontend will work exactly the same way. The only difference is:
- Data is now stored in MySQL instead of SQLite
- Better performance and scalability
- Support for concurrent users
- Professional database features

## Next Steps

After successful MySQL setup:
1. Test all your existing functionality
2. Create some test projects and tasks
3. Verify that all CRUD operations work
4. Check that your templates and static files are working

## Support

If you encounter any issues:
1. Check the error messages carefully
2. Verify your MySQL connection details
3. Ensure MySQL service is running
4. Check that the database exists and is accessible

---

**Note**: This setup preserves all your existing Django models, views, templates, and static files. Only the database backend changes from SQLite to MySQL.
