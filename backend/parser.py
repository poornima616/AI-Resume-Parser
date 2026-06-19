import re
import pdfplumber
import docx
import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "React",
    "Node.js",
    "FastAPI",
    "Flask",
    "MongoDB",
    "AWS",
    "Docker",
    "Git"
]


def read_pdf(path):

    text = ""

    with pdfplumber.open(path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def read_docx(path):

    doc = docx.Document(path)

    text = []

    for para in doc.paragraphs:
        text.append(para.text)

    return "\n".join(text)


def extract_email(text):

    pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    match = re.search(pattern, text)

    return match.group() if match else ""


def extract_phone(text):

    pattern = r'(\+?\d[\d\s\-]{8,15})'

    match = re.search(pattern, text)

    return match.group() if match else ""


def extract_name(text):

    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if (
            len(line.split()) >= 2
            and len(line.split()) <= 4
            and "@" not in line
            and not any(char.isdigit() for char in line)
        ):
            return line

    return ""


def extract_skills(text):

    skills = []

    for skill in SKILLS_DB:

        if skill.lower() in text.lower():
            skills.append(skill)

    return list(set(skills))


def extract_linkedin(text):

    pattern = r'linkedin\.com/in/[A-Za-z0-9_-]+'

    match = re.search(pattern, text)

    return match.group() if match else ""


def extract_github(text):

    pattern = r'github\.com/[A-Za-z0-9_-]+'

    match = re.search(pattern, text)

    return match.group() if match else ""


def extract_section(text, section_name):

    lines = text.split("\n")

    section_data = []

    start = False

    stop_keywords = [
        "education",
        "experience",
        "work experience",
        "projects",
        "certifications",
        "skills",
        "activities"
    ]

    for line in lines:

        clean_line = line.strip().lower()

        if section_name.lower() == clean_line:
            start = True
            continue

        if start:

            if (
                clean_line in stop_keywords
                and clean_line != section_name.lower()
            ):
                break

            if line.strip():
                section_data.append(line.strip())

    return section_data


def parse_resume(file_path):

    if file_path.endswith(".pdf"):
        text = read_pdf(file_path)

    elif file_path.endswith(".docx"):
        text = read_docx(file_path)

    else:
        return {"error": "Unsupported file format"}

    result = {

        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "skills": extract_skills(text),

        "education": extract_section(
            text,
            "education"
        ),

        "experience": extract_section(
            text,
            "experience"
        ),

        "projects": extract_section(
            text,
            "projects"
        ),

        "certifications": extract_section(
            text,
            "certifications"
        ),

        "linkedin": extract_linkedin(text),

        "github": extract_github(text)
    }

    return result