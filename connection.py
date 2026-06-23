import mysql.connector
from mysql.connector import Error
import logging
from config import DB_CONFIG

logger = logging.getLogger(__name__)

class DatabaseConnection:
    """Handle MySQL database connections"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
            cls._instance.connection = None
        return cls._instance
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            if self.connection.is_connected():
                db_info = self.connection.get_server_info()
                logger.info(f"Successfully connected to MySQL Server version {db_info}")
                return self.connection
        except Error as e:
            logger.error(f"Error while connecting to MySQL: {e}")
            raise
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            logger.info("MySQL connection is closed")
    
    def execute_query(self, query, params=None, fetch_one=False):
        """Execute a SELECT query"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if fetch_one:
                result = cursor.fetchone()
            else:
                result = cursor.fetchall()
            
            cursor.close()
            return result
        except Error as e:
            logger.error(f"Error executing query: {e}")
            raise
    
    def execute_update(self, query, params=None, batch_data=None):
        """Execute INSERT, UPDATE, or DELETE query"""
        try:
            cursor = self.connection.cursor()
            
            if batch_data:
                cursor.executemany(query, batch_data)
            elif params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            self.connection.commit()
            affected_rows = cursor.rowcount
            cursor.close()
            return affected_rows
        except Error as e:
            self.connection.rollback()
            logger.error(f"Error executing update: {e}")
            raise
    
    def call_procedure(self, procedure_name, args=None):
        """Call a stored procedure"""
        try:
            cursor = self.connection.cursor()
            cursor.callproc(procedure_name, args or [])
            result = cursor.fetchall()
            self.connection.commit()
            cursor.close()
            return result
        except Error as e:
            self.connection.rollback()
            logger.error(f"Error calling procedure: {e}")
            raise

def get_db_connection():
    """Get singleton database connection"""
    db = DatabaseConnection()
    if db.connection is None or not db.connection.is_connected():
        db.connect()
    return db
