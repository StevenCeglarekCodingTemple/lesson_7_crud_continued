from sqlalchemy import create_engine, Integer, Text, String, ForeignKey, DateTime, Table, Column, select, func
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Mapped, mapped_column, selectinload
from datetime import datetime

Base = declarative_base()

# Create engine and session
engine = create_engine('sqlite:///school_t.db', echo=True)

Session = sessionmaker(bind=engine)
session = Session()

# Association table using Table object with Column
# Association Table
student_course = Table(
    'student_course',
    Base.metadata,
    Column('student_id', Integer, ForeignKey('students.id'), primary_key=True),
    Column('course_id', Integer, ForeignKey('courses.id'), primary_key=True)
)

class Student(Base):
    __tablename__ = 'students'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    
    # Many to many relationship using declarative mapping
    courses: Mapped[list['Course']] = relationship('Course', secondary=student_course, back_populates='students')

    def __repr__(self):
        return f'Student Name: {self.name}, Student Email: {self.email}'
    
class Course(Base):
    __tablename__ = 'courses'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text)
    
    # Many to many relationship using declarative mapping
    students: Mapped[list['Student']] = relationship('Student', secondary=student_course, back_populates='courses')
    
    def __repr__(self):
        return f'Course Title: {self.title}, Course Description: {self.description}'

    
# Create all tables
# Base.metadata.create_all(engine)

# Drop all tables (be careful!)
# Base.metadata.drop_all(engine)

# Create single record using declarative models
# new_student = Student(name='Jeff Haze', email='jeff@example.com')
# session.add(new_student)
# session.commit()

# Create multiple records
# students = [
#     Student(name='Bob Johanson', email='bob@aol.com'),
#     Student(name='Maria Gonzalas', email='maria@gmail.com'),
#     Student(name='Steve Rodgers', email='steve@mail.com')
# ]
# session.add_all(students)
# session.commit()

# Create courses using declarative models
# python_course = Course(title='Python Programming', description="Learn Python basics")
# sql_course = Course(title='SQL Fundamentals', description='Database querying')
# session.add_all([python_course, sql_course])
# session.commit()

# Create many to many relationship
# Method 1: using association table
# jeff = session.query(Student).filter_by(name='Jeff Haze').first()
# python_course = session.query(Course).filter_by(title='Python Programming').first()
# jeff.courses.append(python_course)
# session.commit()

# steve = session.query(Student).filter_by(email='steve@mail.com').first()
# sql_course = session.query(Course).filter_by(title='SQL Fundamentals').first()
# sql_course.students.append(steve)
# session.commit()

# student = session.get(Student, 1)  # SELECT * FROM students WHERE id = 1
# student2 = session.get(Student, 4)  # SELECT * FROM students WHERE id = 4
# print("\n-------------------- Maria --------------")
# print(student)
# print(student2)
# print(f"Student Name: {student.name}, Student Email: {student.email}")
# print(student.email)

# # # Show one of the courses a student is signed up for
# if student.courses:
#     print("First Course: ", student.courses[0].title)
    
# q = select(Student).where(Student.name.like("%son%")).order_by(Student.name.asc())
# SELECT * FROM students WHERE name like '%on%'

# for s in session.execute(q).scalars():
#     print("Matched:", s.name)

# all_students = session.query(Student).all()

# for s in all_students:
#     print(s)
    
# student_by_id = session.query(Student).filter_by(id=1).first()

# print(student_by_id)

# student_by_name = session.query(Student).filter_by(name="Steve Rodgers").first()
# print(student_by_name)

# # Query with relationships
# student_with_course = session.query(Student).filter_by(email='steve@mail.com').first()

# student_with_course.courses.append(python_course)
# session.commit()

# print(f"Student Name: {student_with_course.name}")
# for course in student_with_course.courses:
#     print(f"--- {course.title}")
    
# student = session.query(Student).filter_by(email='maria@gmail.com').first()
# student.name = 'Jessica Gonzalas'
# student.email = 'jGonzalas@aol.com'
# session.commit()

# session.query(Course).filter(Course.title.like('%prog%')).update({
#     Course.title: "Java Programming",
#     Course.description: "Learn Java basics"
# })
# session.commit()

# steve = session.query(Student).filter_by(name="Steve Rodgers").first()
# java_course = session.query(Course).filter_by(title='Java Programming').first()
# steve.courses.remove(java_course)
# session.commit()

student_to_delete = session.query(Student).filter_by(name='Bob Johanson').first()
session.delete(student_to_delete)
session.commit()

steve = session.query(Student).filter_by(name="Steve Rodgers").first()
session.delete(steve)
session.commit()