from sqlalchemy import create_engine, String, DateTime, Text, Boolean, Float, ForeignKey, Table, Column
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column, relationship
from datetime import datetime

# SQLite (file-based database)
engine = create_engine('sqlite:///social_media.db', echo=True)

# PostgreSQL
# engine = create_engine('postgresql://user:password@localhost/dbname')

# MySQL
# engine = create_engine('mysql+pymysql://user:password@localhost/dbname')

# Create declarative base
Base = declarative_base()

# Create session factory
Session = sessionmaker(bind=engine)
session = Session()

# One to many Relationship

class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)

    # One to many relationship
    posts: Mapped[list['Post']] = relationship('Post', back_populates='author', cascade='all, delete-orphan')
    
class Post(Base):
    __tablename__ = 'posts'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)

    # Many to one relationship
    author: Mapped['User'] = relationship('User', back_populates='posts')
    
    
# Base.metadata.create_all(engine)

# user1 = User(username='Bob954')
# session.add(user1)
# session.commit()

# post1 = Post(
#     title="My Second Post",
#     content='Hey everyone, this is my second post!!',
#     user_id=1
# )
# session.add(post1)
# session.commit()

posts_with_authors = session.query(Post).join(User).all() 
# SELECT * FROM posts JOIN users ON users.id = user_id;

for post in posts_with_authors:
    print(f"'{post.content}' by {post.author.username}")
    
all_users = session.query(User).all()

count_all_users = session.query(User).count()

print(all_users)
print(count_all_users)