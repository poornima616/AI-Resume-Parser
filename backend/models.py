from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String,Text

Base = declarative_base()

class Resume(Base):

    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True,index=True)

    name = Column(String)
    email = Column(String)
    phone = Column(String)

    skills = Column(Text)
    education = Column(Text)
    experience = Column(Text)

    projects = Column(Text)
    certifications = Column(Text)

    linkedin = Column(String)
    github = Column(String)