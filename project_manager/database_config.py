# Database Configuration
# Update these values according to your MySQL setup

MYSQL_CONFIG = {
    'ENGINE': 'django.db.backends.mysql',
    'NAME': 'project_manager_db',
    'USER': 'root',
    'PASSWORD': 'Sanju@123',  # Your actual MySQL password
    'HOST': 'localhost',
    'PORT': '3306',
    'OPTIONS': {
        'charset': 'utf8mb4',
        'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
    },
}

# Alternative: If you want to use environment variables (recommended for production)
import os

# Uncomment these lines if you want to use environment variables
# MYSQL_CONFIG = {
#     'ENGINE': 'django.db.backends.mysql',
#     'NAME': os.environ.get('DB_NAME', 'project_manager_db'),
#     'USER': os.environ.get('DB_USER', 'root'),
#     'PASSWORD': os.environ.get('DB_PASSWORD', ''),
#     'HOST': os.environ.get('DB_HOST', 'localhost'),
#     'PORT': os.environ.get('DB_PORT', '3306'),
#     'OPTIONS': {
#         'charset': 'utf8mb4',
#         'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
#     },
# }
