import logging
import sys
import time
from datetime import datetime
from etl.data_loader import DataLoader
from etl.data_cleaner import DataCleaner
from etl.data_transformer import DataTransformer
from analytics.queries import Analytics
from database.connection import get_db_connection

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('etl_pipeline.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def wait_for_database():
    """Wait for database to be ready"""
    max_retries = 30
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            db = get_db_connection()
            db.connect()
            logger.info("Database connection successful!")
            return True
        except Exception as e:
            retry_count += 1
            logger.warning(f"Database not ready, retrying... ({retry_count}/{max_retries})")
            time.sleep(2)
    
    logger.error("Could not connect to database after retries")
    return False

def run_etl_pipeline():
    """Execute the complete ETL pipeline"""
    logger.info("=" * 80)
    logger.info("STARTING STUDENT DATABASE ETL PIPELINE")
    logger.info("=" * 80)
    
    start_time = datetime.now()
    
    try:
        # Step 1: Wait for database
        logger.info("\n[STEP 1] Connecting to database...")
        if not wait_for_database():
            logger.error("Failed to connect to database. Exiting.")
            return False
        
        # Step 2: Load data
        logger.info("\n[STEP 2] Loading data from CSV files...")
        loader = DataLoader()
        
        students_df = loader.load_csv('students.csv')
        courses_df = loader.load_csv('courses.csv')
        grades_df = loader.load_csv('grades.csv')
        
        if students_df is None or courses_df is None or grades_df is None:
            logger.error("Failed to load required CSV files")
            return False
        
        logger.info(f"Loaded Data Summary:")
        logger.info(f"  - Students: {len(students_df)} records")
        logger.info(f"  - Courses: {len(courses_df)} records")
        logger.info(f"  - Grades: {len(grades_df)} records")
        
        # Step 3: Clean data
        logger.info("\n[STEP 3] Cleaning and validating data...")
        cleaner = DataCleaner()
        
        students_df = cleaner.clean_students_data(students_df)
        courses_df = cleaner.clean_courses_data(courses_df)
        grades_df = cleaner.clean_grades_data(grades_df)
        
        cleaning_report = cleaner.get_cleaning_report()
        logger.info(f"Cleaning Report:")
        logger.info(f"  - Warnings: {len(cleaning_report['warnings'])}")
        logger.info(f"  - Errors: {len(cleaning_report['errors'])}")
        
        for warning in cleaning_report['warnings']:
            logger.warning(f"    {warning}")
        
        logger.info(f"Cleaned Data Summary:")
        logger.info(f"  - Students after cleaning: {len(students_df)} records")
        logger.info(f"  - Courses after cleaning: {len(courses_df)} records")
        logger.info(f"  - Grades after cleaning: {len(grades_df)} records")
        
        # Step 4: Transform and Load
        logger.info("\n[STEP 4] Transforming and loading data into database...")
        transformer = DataTransformer()
        
        try:
            students_inserted = transformer.insert_students(students_df)
            logger.info(f"  ✓ Inserted {students_inserted} student records")
            
            courses_inserted = transformer.insert_courses(courses_df)
            logger.info(f"  ✓ Inserted {courses_inserted} course records")
            
            grades_inserted = transformer.insert_grades(grades_df)
            logger.info(f"  ✓ Inserted {grades_inserted} grade records")
            
            # Log data quality
            transformer.log_data_quality(
                'student_data_etl',
                len(students_df),
                len(cleaning_report['errors']),
                len(cleaning_report['warnings'])
            )
            
        except Exception as e:
            logger.error(f"Error during data transformation: {e}")
            return False
        
        # Step 5: Run Analytics
        logger.info("\n[STEP 5] Generating analytics report...")
        analytics = Analytics()
        analytics.print_analytics_summary()
        
        # Final Summary
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        logger.info("\n" + "=" * 80)
        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 80)
        logger.info(f"Total Records Processed: {len(students_df) + len(courses_df) + len(grades_df)}")
        logger.info(f"Total Duration: {duration:.2f} seconds")
        logger.info(f"End Time: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info("=" * 80 + "\n")
        
        return True
        
    except Exception as e:
        logger.error(f"Fatal error in ETL pipeline: {e}", exc_info=True)
        return False
    finally:
        # Close database connection
        db = get_db_connection()
        db.disconnect()

def main():
    """Main entry point"""
    success = run_etl_pipeline()
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
