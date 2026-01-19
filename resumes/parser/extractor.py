import re


# ---------------- HELPERS ----------------

def lines(text):
    return [l.strip() for l in text.split('\n') if l.strip()]


def find_email(text):
    m = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return m.group(0) if m else None


def find_phone(text):
    m = re.search(r'(\+91[-\s]?)?[6-9]\d{9}', text)
    return m.group(0) if m else None


# ---------------- NAME ----------------

def extract_name(text):
    for line in lines(text)[:5]:
        if len(line.split()) <= 4 and not re.search(r'@|\d', line):
            return line.title()
    return None


# ---------------- SKILLS ----------------

def extract_skills(text):
    skills = set()
    skill_keywords = [
        'python', 'django', 'fastapi', 'sql', 'git',
        'javascript', 'html', 'css', 'docker',
        'problem solving', 'communication', 'teamwork'
    ]

    text_lower = text.lower()

    for skill in skill_keywords:
        if skill in text_lower:
            skills.add(skill.title())

    return list(skills)


def extract_education(text):
    education = []

    degree_patterns = [
        r'(b\.?tech|m\.?tech|bca|mca|b\.?sc|m\.?sc|mba)',
    ]

    for line in lines(text):
        if any(re.search(p, line.lower()) for p in degree_patterns):
            edu = {}

            edu['degree'] = line

            years = re.findall(r'\d{4}', line)
            if years:
                edu['batch'] = f"{years[0]} - {years[-1]}"

            cgpa = re.search(r'cgpa[:\s]*([\d\.]+)', line.lower())
            if cgpa:
                edu['cgpa'] = cgpa.group(1)

            education.append(edu)

    return education


def extract_experience(text):
    experience = []
    block = {}

    for line in lines(text):

        if re.search(r'(intern|engineer|developer|manager)', line.lower()):
            block['role'] = line

        elif re.search(r'(pvt|ltd|technologies|solutions|company)', line.lower()):
            block['company'] = line

        years = re.findall(r'\d{4}', line)
        if years:
            block['start_date'] = years[0]
            block['end_date'] = years[-1]

        if len(block) >= 3:
            experience.append(block)
            block = {}

    return experience


def extract_data(text):
    return {
        "name": extract_name(text),
        "email": find_email(text),
        "phone": find_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
    }
