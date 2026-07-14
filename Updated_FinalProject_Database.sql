CREATE DATABASE course_list;

-- =====================================================
-- 1. Departments
-- =====================================================
CREATE TABLE departments 
(
    department_ID       VARCHAR(10)                         PRIMARY KEY,
    department_name     VARCHAR(50)     NOT NULL
) ;
 
-- =====================================================
-- 2. Instructors
-- =====================================================
CREATE TABLE instructors 
(
    instructor_ID       INT             AUTO_INCREMENT      PRIMARY KEY,
    first_name          VARCHAR(50)     NOT NULL,
    last_name           VARCHAR(50)     NOT NULL,
    department_ID       VARCHAR(10)     NOT NULL,

    FOREIGN KEY (department_ID) REFERENCES departments(department_ID) ON UPDATE CASCADE ON DELETE RESTRICT
) ;
 
 
-- =====================================================
-- 3. Courses 
-- =====================================================
CREATE TABLE courses 
(
    course_ID           INT             AUTO_INCREMENT      PRIMARY KEY,
    course_name         VARCHAR(150)    NOT NULL,
    department_ID       VARCHAR(10)     NOT NULL,

    FOREIGN KEY (department_ID) REFERENCES departments(department_ID) ON UPDATE CASCADE ON DELETE RESTRICT
) ;
 
 
-- =====================================================
-- 4. Course Offerings (Composite Primary Key)
-- =====================================================
CREATE TABLE course_offerings 
(
    offering_ID         INT             AUTO_INCREMENT,
    course_ID           INT             NOT NULL,
    instructor_ID       INT             NOT NULL,
    academic_year       INT             NOT NULL,
    semester            VARCHAR(3)      NOT NULL,
    course_section      VARCHAR(50)     NOT NULL,
 
    PRIMARY KEY(offering_ID, semester),

    FOREIGN KEY(course_ID)      REFERENCES courses(course_ID)         ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY(instructor_ID)  REFERENCES instructors(instructor_ID) ON UPDATE CASCADE ON DELETE RESTRICT
) ;
 
 
-- =====================================================
-- 5. Schedule Time
-- =====================================================
CREATE TABLE schedule_time 
(
    offering_ID         INT             NOT NULL,
    semester            VARCHAR(3)      NOT NULL,
    days                VARCHAR(3)      NOT NULL,
    start_time          TIME            NOT NULL,
    end_time            TIME            NOT NULL,
 
    PRIMARY KEY(offering_ID, semester),
    FOREIGN KEY(offering_ID, semester) REFERENCES course_offerings(offering_ID, semester) ON UPDATE CASCADE ON DELETE CASCADE
) ;
 
 
-- =====================================================
-- 6. Course Database VIEW
-- =====================================================
CREATE VIEW course_database_view AS
SELECT
    co.academic_year,
    co.semester,
    c.course_ID,
    co.course_section,
    c.course_name,
    d.department_name,
    CONCAT(i.first_name, ' ', i.last_name) AS instructor,
    st.days,
    st.start_time,
    st.end_time
FROM course_offerings co
JOIN courses c              ON co.course_ID = c.course_ID
JOIN departments d          ON c.department_ID = d.department_ID
JOIN instructors i          ON co.instructor_ID = i.instructor_ID
JOIN schedule_time st       ON co.offering_ID = st.offering_ID AND co.semester = st.semester;


-- =====================================================
-- INSERT
-- =====================================================

-- =====================================================
-- 1. Departments
-- =====================================================

INSERT INTO departments
(department_ID,department_name)
VALUES
('CIS','Computer & Information Sciences');

INSERT INTO departments
(department_ID,department_name)
VALUES
('IB','International Business');

INSERT INTO departments
(department_ID,department_name)
VALUES
('ECON','Economics');

INSERT INTO departments
(department_ID,department_name)
VALUES
('JPN','Japanese');

INSERT INTO departments
(department_ID,department_name)
VALUES
('POLS','Political Science');

-- =====================================================
-- 2. Instructors
-- =====================================================

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('Michael','Williams','CIS');

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('Sarah','Miller','CIS');

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('William','Swinton','IB');

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('John','Boyle','IB');

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('David','Lebow','ECON');

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('Yuki','Honda','JPN');

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('Kazuko','Saito','JPN');

INSERT INTO instructors
(first_name,last_name,department_ID)
VALUES
('James','Brown','POLS');

-- =====================================================
-- 3. Courses 
-- =====================================================

INSERT INTO courses
(course_name,department_ID)
VALUES
('Introduction to C Programming','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Mathematical Concepts in Computing','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Information Systems Analysis','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Component-Based Software Design','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Data Structures','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Operating Systems','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Computer Networking','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Artificial Intelligence','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Fundamentals of Asian Business','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('International Business Fundamentals','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Marketing Management','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Financial Management','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Law of Contracts','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('International Trade','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Global Business Policies','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Macroeconomic Principles','ECON');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Microeconomic Principles','ECON');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Global Economic Issues','ECON');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Economics of Japan','ECON');

INSERT INTO courses
(course_name,department_ID)
VALUES
('History of Economic Thought','ECON');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Japanese Elements I','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Japanese Elements II','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Intermediate Japanese I','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Intermediate Japanese II','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Advanced Japanese I','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Advanced Japanese II','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Japanese for Business','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Practical Japanese','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Oral Intensive Japanese','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('The American Political System','POLS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Foreign Governments and Politics','POLS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('International Politics','POLS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Politics of the Global Economy','POLS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('East Asia and the United States','POLS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Database Management Systems','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Cybersecurity Principles','CIS');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Strategic Management','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Business Communication','IB');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Kanji I','JPN');

INSERT INTO courses
(course_name,department_ID)
VALUES
('Kanji II','JPN');

-- =====================================================
-- 4. Course Offerings (Composite Primary Key)
-- =====================================================

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(1,1,1,2025,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(2,2,2,2025,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(3,3,1,2024,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(4,4,2,2026,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(5,5,1,2024,'FAL','702');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(6,6,2,2025,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(7,7,1,2025,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(8,8,2,2024,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(9,9,3,2026,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(10,10,4,2024,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(11,11,3,2025,'FAL','702');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(12,12,4,2025,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(13,13,3,2024,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(14,14,4,2026,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(15,15,3,2024,'SUM','702');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(16,16,5,2025,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(17,17,5,2025,'FAL','702');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(18,18,5,2024,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(19,19,5,2026,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(20,20,5,2024,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(21,21,6,2025,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(22,22,7,2025,'SPR','702');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(23,23,6,2024,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(24,24,7,2026,'SUM','702');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(25,25,6,2024,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(26,26,7,2025,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(27,27,6,2025,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(28,28,7,2024,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(29,29,6,2026,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(30,30,8,2024,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(31,31,8,2025,'SPR','702');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(32,32,8,2025,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(33,33,8,2024,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(34,34,8,2026,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(35,35,1,2024,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(36,36,2,2025,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(37,37,3,2025,'SPR','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(38,38,4,2024,'FAL','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(39,39,6,2026,'SUM','701');

INSERT INTO course_offerings
(offering_ID,course_ID,instructor_ID,academic_year,semester,course_section)
VALUES
(40,40,7,2024,'SPR','701');

-- =====================================================
-- 5. Schedule Time
-- =====================================================

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(1,'SPR','MWF','08:40:00','09:40:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(2,'FAL','TTH','08:40:00','10:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(3,'SUM','MWF','09:50:00','10:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(4,'SPR','TTH','10:20:00','11:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(5,'FAL','MWF','11:00:00','12:00:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(6,'SUM','TTH','13:00:00','14:30:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(7,'SPR','MWF','12:40:00','13:40:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(8,'FAL','TTH','14:40:00','16:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(9,'SUM','MWF','13:50:00','14:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(10,'SPR','TTH','16:20:00','17:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(11,'FAL','MWF','15:00:00','16:00:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(12,'SUM','TTH','08:40:00','10:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(13,'SPR','MWF','16:10:00','17:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(14,'FAL','TTH','10:20:00','11:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(15,'SUM','MWF','17:20:00','18:20:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(16,'SPR','TTH','13:00:00','14:30:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(17,'FAL','MWF','08:40:00','09:40:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(18,'SUM','TTH','14:40:00','16:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(19,'SPR','MWF','09:50:00','10:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(20,'FAL','TTH','16:20:00','17:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(21,'SUM','MWF','11:00:00','12:00:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(22,'SPR','TTH','08:40:00','10:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(23,'FAL','MWF','12:40:00','13:40:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(24,'SUM','TTH','10:20:00','11:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(25,'SPR','MWF','13:50:00','14:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(26,'FAL','TTH','13:00:00','14:30:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(27,'SUM','MWF','15:00:00','16:00:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(28,'SPR','TTH','14:40:00','16:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(29,'FAL','MWF','16:10:00','17:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(30,'SUM','TTH','16:20:00','17:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(31,'SPR','MWF','17:20:00','18:20:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(32,'FAL','TTH','18:00:00','19:30:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(33,'SUM','MWF','18:30:00','19:30:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(34,'SPR','TTH','19:40:00','21:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(35,'FAL','MWF','19:40:00','20:40:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(36,'SUM','TTH','08:40:00','10:10:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(37,'SPR','MWF','08:40:00','09:40:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(38,'FAL','TTH','10:20:00','11:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(39,'SUM','MWF','09:50:00','10:50:00');

INSERT INTO schedule_time
(offering_ID,semester,days,start_time,end_time)
VALUES
(40,'SPR','TTH','13:00:00','14:30:00');