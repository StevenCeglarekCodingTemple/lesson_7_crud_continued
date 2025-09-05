from sqlalchemy import create_engine, Integer, Text, String, ForeignKey, DateTime, Table, Column
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Mapped, mapped_column
from datetime import datetime

Base = declarative_base()

# Create engine and session
engine = create_engine('sqlite:///school_m.db', echo=True)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


# Association model using declarative mapping
class Enrollment(Base):
    __tablename__ = 'enrollments'
    
    student_id: Mapped[int] = mapped_column(Integer, ForeignKey('students.id'), primary_key=True)
    course_id: Mapped[int] = mapped_column(Integer, ForeignKey('courses.id'), primary_key=True)
    enrollment_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    grades: Mapped[str] = mapped_column(String(2)) # A, B, C, D, F
    notes: Mapped[str] = mapped_column(Text)
    
    # Relationships to parent tables using declarative mapping
    student: Mapped['Student'] = relationship('Student', back_populates='enrollments')
    course: Mapped['Course'] = relationship('Course', back_populates='enrollments')
    
class Student(Base):
    __tablename__ = 'students'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    
    # Many to many relationship through association model
    enrollments: Mapped[list['Enrollment']] = relationship('Enrollment', back_populates='student')
    courses: Mapped[list['Course']] = relationship('Course', secondary='enrollments', viewonly=True)
    
class Course(Base):
    __tablename__ = 'courses'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text)
    
    # Many to many relationship through association model
    enrollments: Mapped[list['Enrollment']] = relationship('Enrollment', back_populates='course')
    students: Mapped[list['Student']] = relationship('Student', secondary='enrollments', viewonly=True)
    
    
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
# Method 2: using association model
enrollment = Enrollment(
    student_id=2,
    course_id=2,
    grades='B',
    notes="Great Student"
)
session.add(enrollment)
session.commit()