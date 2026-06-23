===============================================
স্টুডেন্ট ডাটাবেস ম্যানেজমেন্ট সিস্টেম
ডাটা ইঞ্জিনিয়ার প্রজেক্ট
===============================================

✅ এই গাইডটি Nagad ইন্টারভিউর জন্য Data Engineer প্রজেক্ট সেটআপ করবে।

📋 বিষয়বস্তু:
1. প্রিকোয়ারেজিট এবং ইনস্টলেশন
2. পদে পদে সেটআপ প্রক্রিয়া
3. প্রজেক্ট চালানোর উপায়
4. সমস্যা সমাধান

===============================================
ধাপ ১: প্রজেক্ট ফাইল ডাউনলোড বা তৈরি করুন
===============================================

প্রথমে প্রজেক্ট ফোল্ডার তৈরি করুন:

$ mkdir student-data-engineer-system
$ cd student-data-engineer-system

প্রজেক্ট ফাইলগুলো ডাউনলোড করুন অথবা নিম্নের লিঙ্ক থেকে clone করুন:

$ git clone <project-repo-link> .

অথবা সব ফাইল আমাদের দেওয়া সোর্স কোড থেকে তৈরি করুন।

===============================================
ধাপ ২: Docker এবং Docker Compose ইনস্টল করুন
===============================================

Windows ইউজারদের জন্য:
1. Docker Desktop ডাউনলোড করুন: https://www.docker.com/products/docker-desktop
2. ইনস্টলার চালান এবং সব অপশন accept করুন
3. কম্পিউটার restart করুন
4. Docker চলছে কিনা check করুন

ম্যাক ইউজারদের জন্য:
1. Docker Desktop ডাউনলোড করুন (Apple Silicon বা Intel version)
2. Applications ফোল্ডারে Docker.app ড্র্যাগ করুন
3. Launchpad থেকে Docker চালু করুন

লিনাক্স ইউজারদের জন্য:
$ sudo apt-get update
$ sudo apt-get install docker.io docker-compose
$ sudo usermod -aG docker $USER
$ newgrp docker

Docker ইনস্টল হয়েছে যাচাই করুন:
$ docker --version
$ docker-compose --version

===============================================
ধাপ ৩: প্রজেক্ট ফাইল চেক করুন
===============================================

প্রজেক্ট ফোল্ডারে এই ফাইলগুলো থাকা প্রয়োজন:

✓ docker-compose.yml        (Docker সেটআপ ফাইল)
✓ Dockerfile              (Python app এর জন্য)
✓ requirements.txt         (Python libraries)
✓ config.py              (Configuration ফাইল)
✓ main.py                (Main ETL script)
✓ database/schema.sql    (Database structure)
✓ database/connection.py (Database connection)
✓ etl/ folder            (Data processing files)
✓ analytics/ folder      (Analytics queries)
✓ data/ folder           (CSV files)

ফাইলগুলো check করুন:
$ ls -la

===============================================
ধাপ ৪: Docker-এ প্রজেক্ট চালান (সহজ পদ্ধতি)
===============================================

🎯 এটি সবচেয়ে সহজ এবং সুপারিশকৃত পদ্ধতি

ধাপ ৪.১: Terminal/Command Prompt খুলুন
- Windows: cmd.exe অথবা PowerShell খুলুন
- Mac/Linux: Terminal খুলুন

ধাপ ৪.২: প্রজেক্ট ফোল্ডারে যান
$ cd student-data-engineer-system

ধাপ ৪.৩: Docker Containers শুরু করুন
$ docker-compose up --build

প্রথমবার run করলে ডাউনলোড সময় লাগবে (৫-১০ মিনিট)।

অপেক্ষা করুন যতক্ষণ এই message না দেখেন:
✓ "Database connection successful!"
✓ "STARTING STUDENT DATABASE ETL PIPELINE"

ধাপ ৪.৪: পূর্ণ প্রসেস দেখুন

আপনার screen-এ দেখবেন:

[STEP 1] Connecting to database...
✓ Database connection successful!

[STEP 2] Loading data from CSV files...
✓ Loaded Students: 30 records
✓ Loaded Courses: 28 records
✓ Loaded Grades: 70 records

[STEP 3] Cleaning and validating data...
✓ Students after cleaning: 30 records
✓ Courses after cleaning: 28 records
✓ Grades after cleaning: 70 records

[STEP 4] Transforming and loading data into database...
✓ Inserted 30 student records
✓ Inserted 28 course records
✓ Inserted 70 grade records

[STEP 5] Generating analytics report...

================================================================================
ENROLLMENT STATISTICS
================================================================================
   total_students: 30
   active_students: 30

এবং আরও অনেক analytics রিপোর্ট...

================================================================================
ETL PIPELINE COMPLETED SUCCESSFULLY
================================================================================

ধাপ ৪.৫: Logs দেখুন (Optional)

অন্য terminal থেকে logs দেখুন:
$ docker-compose logs -f python_app

Ctrl+C দিয়ে logs থেকে বের হন

===============================================
ধাপ ৫: বিনা Docker-এ চালান (Advanced)
===============================================

যদি Docker ইনস্টল করতে না পারেন:

ধাপ ৫.১: MySQL Server ইনস্টল করুন

Windows-এ:
1. https://dev.mysql.com/downloads/mysql/ থেকে ডাউনলোড করুন
2. ইনস্টালার চালান, সব default অপশন accept করুন
3. MySQL root password সেট করুন (মনে রাখুন)

Mac-এ:
$ brew install mysql
$ mysql.server start

Linux-এ:
$ sudo apt-get install mysql-server
$ sudo service mysql start

ধাপ ৫.২: Python 3.9+ ইনস্টল করুন

Windows-এ:
1. https://www.python.org/downloads/ থেকে Python ডাউনলোড করুন
2. ইনস্টলার চালান
3. "Add Python to PATH" চেক করুন

Mac/Linux-এ:
$ brew install python3 (Mac)
$ sudo apt-get install python3 python3-pip (Linux)

Check করুন:
$ python3 --version

ধাপ ৫.३: Python Dependencies ইনস্টল করুন

Terminal/Command Prompt খুলুন এবং যান:
$ cd student-data-engineer-system

dependencies ইনস্টল করুন:
$ pip install -r requirements.txt

Verify করুন:
$ pip list

ধাপ ৫.४: Database তৈরি করুন

MySQL login করুন:
$ mysql -u root -p

(নিজের password enter করুন)

এখন এই command run করুন:

mysql> SOURCE database/schema.sql;
mysql> EXIT;

ধাপ ৫.५: .env ফাইল তৈরি করুন

প্রজেক্ট ফোল্ডারে নতুন ফাইল তৈরি করুন ".env":

Windows-এ (Notepad ব্যবহার করুন):
DB_HOST=localhost
DB_PORT=3306
DB_NAME=student_db
DB_USER=root
DB_PASSWORD=আপনার_mysql_password

Mac/Linux-এ:
$ cat > .env << EOF
DB_HOST=localhost
DB_PORT=3306
DB_NAME=student_db
DB_USER=root
DB_PASSWORD=আপনার_mysql_password
EOF

ধাপ ৫.६: প্রজেক্ট চালান

$ python main.py

সব কিছু successfully run হবে।

===============================================
ধাপ ৬: ডাটাবেস থেকে ডাটা Query করুন (Optional)
===============================================

MySQL-এ direct ডাটা দেখুন:

$ mysql -u root -p student_db

এখন query run করুন:

যত জন student আছে দেখুন:
mysql> SELECT COUNT(*) as total_students FROM students;

সব students এর নাম এবং email:
mysql> SELECT student_id, first_name, last_name, email FROM students;

Top 5 students by GPA:
mysql> SELECT first_name, last_name, AVG(grade_points) as gpa 
       FROM students s 
       JOIN grades g ON s.student_id = g.student_id 
       GROUP BY s.student_id 
       ORDER BY gpa DESC 
       LIMIT 5;

Grade distribution:
mysql> SELECT grade_letter, COUNT(*) as count 
       FROM grades 
       WHERE grade_letter IS NOT NULL 
       GROUP BY grade_letter;

===============================================
ধাপ ৭: Logs ফাইল দেখুন
===============================================

ETL pipeline এর logs দেখুন:

$ cat etl_pipeline.log

অথবা Terminal-এ দেখুন:
$ tail -f etl_pipeline.log

===============================================
সমস্যা সমাধান (Troubleshooting)
===============================================

সমস্যা ১: "Database connection refused"
সমাধান:
- MySQL running আছে কিনা check করুন
- Windows: Services-এ MySQL দেখুন
- Mac: brew services list
- Linux: sudo service mysql status

সমস্যা ২: "CSV file not found"
সমাধান:
- data/ folder-এ CSV files আছে কিনা check করুন
- students.csv, courses.csv, grades.csv সব থাকতে হবে

সমস্যা ३: "Docker image build failed"
সমাধান:
$ docker-compose down
$ docker-compose up --build

সমস্যা ४: "Port already in use 3306"
সমাধান:
অন্য application port 3306 use করছে
docker-compose.yml-এ port change করুন:
ports:
  - "3307:3306"

সমস্যা ५: "No module named 'mysql'"
সমাধান:
$ pip install mysql-connector-python

সমস্যা ६: "Permission denied: './main.py'"
সমাধান:
$ chmod +x main.py
$ python main.py

===============================================
সফল হলে কি দেখবেন?
===============================================

✅ Database created successfully
✅ 30 student records inserted
✅ 28 course records inserted
✅ 70 grade records inserted
✅ Analytics report generated
✅ etl_pipeline.log file created
✅ data_quality_logs table populated

===============================================
পরবর্তী ধাপ (Interview এর জন্য প্রস্তুতি)
===============================================

এই প্রজেক্ট শেখায়:

1. ✓ ETL Pipeline Design
2. ✓ MySQL Database Architecture
3. ✓ Data Cleaning & Validation
4. ✓ SQL Analytics Queries
5. ✓ Python Data Processing
6. ✓ Docker Containerization
7. ✓ Error Handling & Logging
8. ✓ Performance Optimization

Interview-এ বলার মতো বৈশিষ্ট্য:

"আমার প্রজেক্ট এ:
- 30টি students এর ডাটা process করি
- Data cleaning এবং validation করি
- Normalized MySQL database design ব্যবহার করি
- Batch insert optimization করি
- Advanced analytics queries লিখি
- Docker-এ containerize করি
- Complete logging এবং error handling করি"

===============================================
Additional Commands
===============================================

Docker কমান্ডগুলো জানার জন্য:

Container status দেখুন:
$ docker-compose ps

Containers থামান:
$ docker-compose stop

Containers বন্ধ করুন এবং delete করুন:
$ docker-compose down

MySQL container-এ enter করুন:
$ docker-compose exec mysql bash

Python app logs দেখুন:
$ docker-compose logs python_app

================================================
📞 সাহায্যের প্রয়োজন হলে:
================================================

১. .env ফাইল ঠিক আছে কিনা check করুন
२. MySQL running আছে কিনা check করুন
३. Python version 3.9+ আছে কিনা check করুন
४. সব CSV files data/ folder-এ আছে কিনা check করুন

================================================
কংগ্রেচুলেশনস! 🎉
================================================

আপনার Data Engineer প্রজেক্ট এখন সম্পূর্ণ!

এটি interview-এ আপনার দক্ষতা প্রদর্শন করবে।

Nagad-এ সফল হোন! 🚀

================================================
