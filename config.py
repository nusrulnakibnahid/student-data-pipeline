import os
from dotenv import load_dotenv

load_dotenv()

# Database Configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', 3306)),
    'database': os.getenv('DB_NAME', 'student_db'),
    'user': os.getenv('DB_USER', 'data_engineer'),
    'password': os.getenv('DB_PASSWORD', 'secure_password')
}

# Application Configuration
APP_CONFIG = {
    'batch_size': 1000,
    'data_folder': 'data/',
    'log_level': 'INFO'
}

# ETL Configuration
ETL_CONFIG = {
    'validate_data': True,
    'clean_duplicates': True,
    'handle_missing_values': True
}
