import logging
from database.connection import get_db_connection
from config import APP_CONFIG

logger = logging.getLogger(__name__)

class DataTransformer:
    """Transform and load data into database"""
    
    def __init__(self):
        self.db = get_db_connection()
        self.batch_size = APP_CONFIG['batch_size']
    
    def insert_students(self, df):
        """Insert student data into database"""
        logger.info(f"Inserting {len(df)} student records")
        
        query = """
        INSERT INTO students (first_name, last_name, email, phone_number, 
                             date_of_birth, enrollment_date, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        data = [
            (row['first_name'], row['last_name'], row['email'], 
             row['phone_number'], row['date_of_birth'], 
             row['enrollment_date'].date(), 'active')
            for _, row in df.iterrows()
        ]
        
        try:
            affected_rows = self.db.execute_update(query, batch_data=data)
            logger.info(f"Successfully inserted {affected_rows} student records")
            return affected_rows
        except Exception as e:
            logger.error(f"Error inserting student data: {e}")
            raise
    
    def insert_departments(self, df):
        """Insert department data into database"""
        logger.info(f"Inserting {len(df)} department records")
        
        query = """
        INSERT INTO departments (department_name, department_code)
        VALUES (%s, %s)
        """
        
        data = [
            (row['department_name'], row['department_code'])
            for _, row in df.iterrows()
        ]
        
        try:
            affected_rows = self.db.execute_update(query, batch_data=data)
            logger.info(f"Successfully inserted {affected_rows} department records")
            return affected_rows
        except Exception as e:
            logger.error(f"Error inserting department data: {e}")
            raise
    
    def insert_courses(self, df):
        """Insert course data into database"""
        logger.info(f"Inserting {len(df)} course records")
        
        query = """
        INSERT INTO courses (course_name, course_code, department_id, credits, semester)
        VALUES (%s, %s, %s, %s, %s)
        """
        
        data = [
            (row['course_name'], row['course_code'], row['department_id'],
             row['credits'], row.get('semester', 1))
            for _, row in df.iterrows()
        ]
        
        try:
            affected_rows = self.db.execute_update(query, batch_data=data)
            logger.info(f"Successfully inserted {affected_rows} course records")
            return affected_rows
        except Exception as e:
            logger.error(f"Error inserting course data: {e}")
            raise
    
    def insert_grades(self, df):
        """Insert grades data into database"""
        logger.info(f"Inserting {len(df)} grade records")
        
        query = """
        INSERT INTO grades (student_id, course_id, semester, grade_points,
                           attendance, assignment_score, midterm_score, 
                           final_score, total_score, grade_letter, recorded_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        data = [
            (row['student_id'], row['course_id'], row['semester'],
             row.get('grade_points'), row.get('attendance'), 
             row.get('assignment_score'), row.get('midterm_score'),
             row.get('final_score'), row.get('total_score'),
             row.get('grade_letter'), row.get('recorded_date'))
            for _, row in df.iterrows()
        ]
        
        try:
            affected_rows = self.db.execute_update(query, batch_data=data)
            logger.info(f"Successfully inserted {affected_rows} grade records")
            return affected_rows
        except Exception as e:
            logger.error(f"Error inserting grades data: {e}")
            raise
    
    def insert_enrollments(self, df):
        """Insert enrollment data into database"""
        logger.info(f"Inserting {len(df)} enrollment records")
        
        query = """
        INSERT INTO enrollments (student_id, course_id, semester, 
                                enrollment_date, completion_status)
        VALUES (%s, %s, %s, %s, %s)
        """
        
        data = [
            (row['student_id'], row['course_id'], row['semester'],
             row.get('enrollment_date'), row.get('completion_status', 'enrolled'))
            for _, row in df.iterrows()
        ]
        
        try:
            affected_rows = self.db.execute_update(query, batch_data=data)
            logger.info(f"Successfully inserted {affected_rows} enrollment records")
            return affected_rows
        except Exception as e:
            logger.error(f"Error inserting enrollments data: {e}")
            raise
    
    def log_data_quality(self, process_name, record_count, error_count, warning_count):
        """Log data quality metrics"""
        query = """
        INSERT INTO data_quality_logs (process_name, record_count, error_count, 
                                      warning_count, status)
        VALUES (%s, %s, %s, %s, %s)
        """
        
        status = 'failed' if error_count > 0 else ('partial' if warning_count > 0 else 'success')
        
        try:
            self.db.execute_update(
                query,
                params=(process_name, record_count, error_count, warning_count, status)
            )
            logger.info(f"Logged data quality metrics for {process_name}")
        except Exception as e:
            logger.error(f"Error logging data quality: {e}")
