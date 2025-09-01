-- MySQL Password Reset Script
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
