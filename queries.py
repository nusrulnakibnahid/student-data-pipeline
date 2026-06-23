import logging
import pandas as pd
from database.connection import get_db_connection

logger = logging.getLogger(__name__)

class Analytics:
    """Execute analytical queries on student data"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def get_student_performance_by_semester(self):
        """Get average GPA by semester"""
        query = """
        SELECT 
            g.semester,
            COUNT(DISTINCT g.student_id) as total_students,
            ROUND(AVG(g.grade_points), 2) as avg_gpa,
            ROUND(MIN(g.grade_points), 2) as min_gpa,
            ROUND(MAX(g.grade_points), 2) as max_gpa,
            ROUND(AVG(g.total_score), 2) as avg_score
        FROM grades g
        GROUP BY g.semester
        ORDER BY g.semester
        """
        try:
            result = self.db.execute_query(query)
            return pd.DataFrame(result)
        except Exception as e:
            logger.error(f"Error fetching student performance: {e}")
            return None
    
    def get_top_students(self, limit=10):
        """Get top performing students"""
        query = """
        SELECT 
            s.student_id,
            CONCAT(s.first_name, ' ', s.last_name) as student_name,
            s.email,
            COUNT(DISTINCT g.course_id) as courses_taken,
            ROUND(AVG(g.grade_points), 2) as avg_gpa,
            ROUND(AVG(g.total_score), 2) as avg_score
        FROM students s
        LEFT JOIN grades g ON s.student_id = g.student_id
        WHERE s.status = 'active'
        GROUP BY s.student_id
        ORDER BY avg_gpa DESC
        LIMIT %s
        """
        try:
            result = self.db.execute_query(query, params=(limit,))
            return pd.DataFrame(result)
        except Exception as e:
            logger.error(f"Error fetching top students: {e}")
            return None
    
    def get_course_performance(self):
        """Get performance metrics by course"""
        query = """
        SELECT 
            c.course_code,
            c.course_name,
            COUNT(DISTINCT g.student_id) as total_enrolled,
            ROUND(AVG(g.grade_points), 2) as avg_gpa,
            ROUND(AVG(g.total_score), 2) as avg_score,
            SUM(CASE WHEN g.grade_letter = 'F' THEN 1 ELSE 0 END) as fail_count
        FROM courses c
        LEFT JOIN grades g ON c.course_id = g.course_id
        GROUP BY c.course_id
        ORDER BY avg_gpa DESC
        """
        try:
            result = self.db.execute_query(query)
            return pd.DataFrame(result)
        except Exception as e:
            logger.error(f"Error fetching course performance: {e}")
            return None
    
    def get_enrollment_statistics(self):
        """Get enrollment statistics"""
        query = """
        SELECT 
            COUNT(DISTINCT student_id) as total_students,
            COUNT(DISTINCT CASE WHEN status = 'active' THEN student_id END) as active_students,
            COUNT(DISTINCT CASE WHEN status = 'inactive' THEN student_id END) as inactive_students,
            COUNT(DISTINCT CASE WHEN status = 'graduated' THEN student_id END) as graduated_students
        FROM students
        """
        try:
            result = self.db.execute_query(query, fetch_one=True)
            return result
        except Exception as e:
            logger.error(f"Error fetching enrollment statistics: {e}")
            return None
    
    def get_grade_distribution(self):
        """Get grade distribution"""
        query = """
        SELECT 
            g.grade_letter,
            COUNT(*) as count,
            ROUND(COUNT(*) * 100 / (SELECT COUNT(*) FROM grades), 2) as percentage
        FROM grades g
        WHERE g.grade_letter IS NOT NULL
        GROUP BY g.grade_letter
        ORDER BY 
            CASE g.grade_letter
                WHEN 'A+' THEN 1
                WHEN 'A' THEN 2
                WHEN 'B' THEN 3
                WHEN 'C' THEN 4
                WHEN 'F' THEN 5
            END
        """
        try:
            result = self.db.execute_query(query)
            return pd.DataFrame(result)
        except Exception as e:
            logger.error(f"Error fetching grade distribution: {e}")
            return None
    
    def get_department_statistics(self):
        """Get statistics by department"""
        query = """
        SELECT 
            d.department_code,
            d.department_name,
            COUNT(DISTINCT c.course_id) as total_courses,
            COUNT(DISTINCT g.student_id) as total_students,
            ROUND(AVG(g.grade_points), 2) as avg_gpa
        FROM departments d
        LEFT JOIN courses c ON d.department_id = c.department_id
        LEFT JOIN grades g ON c.course_id = g.course_id
        GROUP BY d.department_id
        ORDER BY avg_gpa DESC
        """
        try:
            result = self.db.execute_query(query)
            return pd.DataFrame(result)
        except Exception as e:
            logger.error(f"Error fetching department statistics: {e}")
            return None
    
    def get_student_detailed_report(self, student_id):
        """Get detailed report for a specific student"""
        query = """
        SELECT 
            s.student_id,
            CONCAT(s.first_name, ' ', s.last_name) as student_name,
            s.email,
            s.enrollment_date,
            s.status,
            COUNT(DISTINCT g.course_id) as total_courses,
            ROUND(AVG(g.grade_points), 2) as gpa,
            COUNT(CASE WHEN g.grade_letter = 'A+' THEN 1 END) as grade_a_plus_count,
            COUNT(CASE WHEN g.grade_letter = 'F' THEN 1 END) as fail_count
        FROM students s
        LEFT JOIN grades g ON s.student_id = g.student_id
        WHERE s.student_id = %s
        GROUP BY s.student_id
        """
        try:
            result = self.db.execute_query(query, params=(student_id,), fetch_one=True)
            return result
        except Exception as e:
            logger.error(f"Error fetching student report: {e}")
            return None
    
    def print_analytics_summary(self):
        """Print summary of all analytics"""
        print("\n" + "="*80)
        print("STUDENT DATABASE ANALYTICS SUMMARY")
        print("="*80)
        
        # Enrollment Statistics
        print("\n1. ENROLLMENT STATISTICS")
        print("-" * 80)
        enrollment_stats = self.get_enrollment_statistics()
        if enrollment_stats:
            for key, value in enrollment_stats.items():
                print(f"   {key}: {value}")
        
        # Performance by Semester
        print("\n2. STUDENT PERFORMANCE BY SEMESTER")
        print("-" * 80)
        perf_by_sem = self.get_student_performance_by_semester()
        if perf_by_sem is not None and len(perf_by_sem) > 0:
            print(perf_by_sem.to_string(index=False))
        
        # Top Students
        print("\n3. TOP 5 PERFORMING STUDENTS")
        print("-" * 80)
        top_students = self.get_top_students(limit=5)
        if top_students is not None and len(top_students) > 0:
            print(top_students.to_string(index=False))
        
        # Grade Distribution
        print("\n4. GRADE DISTRIBUTION")
        print("-" * 80)
        grade_dist = self.get_grade_distribution()
        if grade_dist is not None and len(grade_dist) > 0:
            print(grade_dist.to_string(index=False))
        
        # Course Performance
        print("\n5. COURSE PERFORMANCE (Top 5)")
        print("-" * 80)
        course_perf = self.get_course_performance()
        if course_perf is not None and len(course_perf) > 0:
            print(course_perf.head(5).to_string(index=False))
        
        print("\n" + "="*80 + "\n")
