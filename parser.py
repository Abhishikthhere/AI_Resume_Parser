import docx2txt
from pdfminer.high_level import extract_text
import re
import os

def extract_text_from_file(file_path):
    if file_path.endswith('.pdf'):
        return extract_text(file_path)
    elif file_path.endswith('.docx'):
        return docx2txt.process(file_path)
    else:
        return open(file_path, 'r', encoding='utf-8').read()

def extract_education(text):
    edu_keywords = ['Bachelor', 'Master', 'B.Tech', 'M.Tech', 'BSc', 'MSc', 'University', 'College', 'School']
    education = []
    lines = text.split('\n')
    for line in lines:
        if any(keyword in line for keyword in edu_keywords):
            education.append(line.strip())
    return education

def extract_projects(text):
    proj_keywords = ['project', 'developed', 'built', 'created', 'designed']
    projects = []
    lines = text.split('\n')
    for line in lines:
        if any(word in line.lower() for word in proj_keywords):
            projects.append(line.strip())
    return projects

def parse_resume(file_path):
    text = extract_text_from_file(file_path)

    name = text.split('\n')[0].strip()

    email = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    phone = re.findall(r'\+?\d[\d\s\-]{8,}\d', text)

    skills_keywords = ['python', 'java', 'c++', 'machine learning', 'html', 'css', 'javascript']
    skills = [skill for skill in skills_keywords if skill.lower() in text.lower()]

    education = extract_education(text)
    projects = extract_projects(text)

    return {
        'Name': name,
        'Email': email,
        'Phone': phone,
        'Skills': skills,
        'Education': education,
        'Projects': projects
    }
