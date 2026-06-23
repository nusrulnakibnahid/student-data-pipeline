import pandas as pd
import logging
from datetime import datetime
import numpy as np

logger = logging.getLogger(__name__)

class DataCleaner:
    """Clean and validate data"""
    
    def __init__(self):
        self.error_log = []
        self.warning_log = []
    
    def clean_students_data(self, df):
        """Clean student data"""
        logger.info(f"Cleaning student data with {len(df)} records")
        original_count = len(df)
        
        # Remove duplicates based on email
        df = df.drop_duplicates(subset=['email'], keep='first')
        duplicates_removed = original_count - len(df)
        if duplicates_removed > 0:
            self.warning_log.append(f"Removed {duplicates_removed} duplicate email entries")
        
        # Handle missing values
        df['phone_number'] = df['phone_number'].fillna('N/A')
        df['date_of_birth'] = df['date_of_birth'].fillna('2000-01-01')
        
        # Validate email format
        df = df[df['email'].str.contains('@', na=False)]
        
        # Trim whitespace
        string_columns = df.select_dtypes(include=['object']).columns
        for col in string_columns:
            df[col] = df[col].str.strip()
        
        # Add enrollment date if missing
        df['enrollment_date'] = pd.to_datetime(df['enrollment_date'], errors='coerce')
        df['enrollment_date'] = df['enrollment_date'].fillna(pd.Timestamp.now())
        
        logger.info(f"Cleaned student data: {len(df)} records remaining")
        return df
    
    def clean_courses_data(self, df):
        """Clean course data"""
        logger.info(f"Cleaning course data with {len(df)} records")
        original_count = len(df)
        
        # Remove duplicates based on course_code
        df = df.drop_duplicates(subset=['course_code'], keep='first')
        duplicates_removed = original_count - len(df)
        if duplicates_removed > 0:
            self.warning_log.append(f"Removed {duplicates_removed} duplicate course codes")
        
        # Validate credits
        df['credits'] = pd.to_numeric(df['credits'], errors='coerce')
        df['credits'] = df['credits'].fillna(3).astype(int)
        df = df[df['credits'] > 0]
        
        # Trim whitespace
        string_columns = df.select_dtypes(include=['object']).columns
        for col in string_columns:
            df[col] = df[col].str.strip()
        
        logger.info(f"Cleaned course data: {len(df)} records remaining")
        return df
    
    def clean_grades_data(self, df):
        """Clean grades data"""
        logger.info(f"Cleaning grades data with {len(df)} records")
        original_count = len(df)
        
        # Convert scores to numeric
        score_columns = ['attendance', 'assignment_score', 'midterm_score', 'final_score']
        for col in score_columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        
        # Calculate total score
        df['total_score'] = (
            df['assignment_score'].fillna(0) * 0.2 +
            df['midterm_score'].fillna(0) * 0.3 +
            df['final_score'].fillna(0) * 0.5
        )
        
        # Assign letter grades
        df['grade_letter'] = pd.cut(
            df['total_score'],
            bins=[0, 60, 70, 80, 90, 100],
            labels=['F', 'C', 'B', 'A', 'A+'],
            right=True
        )
        
        # Convert grade_points
        grade_point_map = {'A+': 4.0, 'A': 4.0, 'B': 3.0, 'C': 2.0, 'F': 0.0}
        df['grade_points'] = df['grade_letter'].map(grade_point_map)
        
        # Remove invalid records (negative scores, semester < 1)
        df = df[(df['assignment_score'] >= 0) | (df['assignment_score'].isna())]
        df = df[df['semester'] > 0]
        
        # Handle recorded_date
        df['recorded_date'] = pd.to_datetime(df['recorded_date'], errors='coerce')
        df['recorded_date'] = df['recorded_date'].fillna(pd.Timestamp.now())
        
        invalid_removed = original_count - len(df)
        if invalid_removed > 0:
            self.warning_log.append(f"Removed {invalid_removed} invalid grade records")
        
        logger.info(f"Cleaned grades data: {len(df)} records remaining")
        return df
    
    def get_cleaning_report(self):
        """Get cleaning report"""
        return {
            'errors': self.error_log,
            'warnings': self.warning_log
        }
