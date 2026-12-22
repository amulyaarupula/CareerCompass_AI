
import re


# ==================================================
# 1. CAREER DATABASE - 25 CAREER PATHS
# ==================================================

CAREERS = [

    {
        "title": "AI / Machine Learning Developer",
        "category": "Artificial Intelligence",
        "skills": [
            "python", "machine learning", "statistics",
            "sql", "deep learning", "generative ai",
            "pandas", "numpy"
        ],
        "description": "Build intelligent applications and machine learning models.",
        "starter": [
            "Python", "Statistics", "Pandas",
            "Scikit-learn", "Model evaluation"
        ]
    },

    {
        "title": "Software Developer",
        "category": "Software Engineering",
        "skills": [
            "python", "java", "c++", "data structures",
            "html", "css", "javascript", "git"
        ],
        "description": "Design and develop software applications.",
        "starter": [
            "Programming fundamentals", "Data structures",
            "Git", "Problem solving", "Software testing"
        ]
    },

    {
        "title": "Web Developer",
        "category": "Software Engineering",
        "skills": [
            "html", "css", "javascript",
            "python", "django", "react"
        ],
        "description": "Create responsive and interactive websites.",
        "starter": [
            "HTML", "CSS", "JavaScript",
            "Django or React", "Deployment"
        ]
    },

    {
        "title": "Data Analyst",
        "category": "Data & Analytics",
        "skills": [
            "sql", "python", "excel",
            "statistics", "power bi", "pandas"
        ],
        "description": "Analyze data and create meaningful business insights.",
        "starter": [
            "SQL", "Excel", "Statistics",
            "Python", "Power BI"
        ]
    },

    {
        "title": "Cybersecurity Analyst",
        "category": "Cybersecurity",
        "skills": [
            "networking", "linux", "python",
            "security", "operating systems"
        ],
        "description": "Monitor and protect computer systems and networks.",
        "starter": [
            "Networking", "Linux", "Operating systems",
            "Security fundamentals", "Security labs"
        ]
    },

    {
        "title": "Frontend Developer",
        "category": "Web Development",
        "skills": [
            "html", "css", "javascript",
            "react", "responsive design", "git"
        ],
        "description": "Build the visual and interactive parts of websites.",
        "starter": [
            "HTML", "CSS", "JavaScript",
            "React", "Responsive design"
        ]
    },

    {
        "title": "Backend Developer",
        "category": "Software Engineering",
        "skills": [
            "python", "java", "sql",
            "django", "api development", "databases"
        ],
        "description": "Develop server-side logic, APIs and databases.",
        "starter": [
            "Python or Java", "SQL",
            "Django", "REST APIs", "Databases"
        ]
    },

    {
        "title": "Full Stack Developer",
        "category": "Web Development",
        "skills": [
            "html", "css", "javascript",
            "react", "python", "django",
            "sql", "git"
        ],
        "description": "Develop both frontend and backend applications.",
        "starter": [
            "HTML and CSS", "JavaScript",
            "React", "Backend development", "SQL"
        ]
    },

    {
        "title": "Mobile App Developer",
        "category": "Mobile Development",
        "skills": [
            "java", "python", "kotlin",
            "flutter", "dart", "api development"
        ],
        "description": "Create applications for mobile devices.",
        "starter": [
            "Programming", "Kotlin or Dart",
            "Flutter", "Mobile UI", "APIs"
        ]
    },

    {
        "title": "Cloud Developer",
        "category": "Cloud Computing",
        "skills": [
            "python", "linux", "networking",
            "aws", "azure", "docker"
        ],
        "description": "Build and deploy applications using cloud platforms.",
        "starter": [
            "Linux", "Networking", "AWS or Azure",
            "Docker", "Cloud deployment"
        ]
    },

    {
        "title": "Game Developer",
        "category": "Game Development",
        "skills": [
            "c++", "c#", "python",
            "unity", "unreal engine", "game development"
        ],
        "description": "Create interactive games and gaming experiences.",
        "starter": [
            "C++ or C#", "Game design",
            "Unity or Unreal Engine", "3D basics", "Game physics"
        ]
    },

    {
        "title": "Generative AI Developer",
        "category": "Artificial Intelligence",
        "skills": [
            "python", "generative ai", "llm",
            "prompt engineering", "api development",
            "deep learning", "machine learning"
        ],
        "description": "Develop applications using generative AI and language models.",
        "starter": [
            "Python", "Generative AI", "Prompt engineering",
            "LLMs", "AI APIs"
        ]
    },

    {
        "title": "DevOps Engineer",
        "category": "Cloud & DevOps",
        "skills": [
            "linux", "git", "docker",
            "kubernetes", "python", "ci/cd"
        ],
        "description": "Automate software development and deployment workflows.",
        "starter": [
            "Linux", "Git", "Python",
            "Docker", "CI/CD"
        ]
    },

    {
        "title": "Computer Vision Engineer",
        "category": "Artificial Intelligence",
        "skills": [
            "python", "opencv", "deep learning",
            "machine learning", "numpy", "image processing"
        ],
        "description": "Build systems that understand images and videos.",
        "starter": [
            "Python", "OpenCV", "NumPy",
            "Image processing", "Deep learning"
        ]
    },

    {
        "title": "NLP Engineer",
        "category": "Artificial Intelligence",
        "skills": [
            "python", "nlp", "deep learning",
            "machine learning", "generative ai",
            "statistics", "llm"
        ],
        "description": "Develop systems that understand and process human language.",
        "starter": [
            "Python", "NLP", "Machine learning",
            "Deep learning", "Language models"
        ]
    },

    {
        "title": "Data Scientist",
        "category": "Data Science",
        "skills": [
            "python", "statistics", "sql",
            "machine learning", "pandas", "numpy",
            "data visualization"
        ],
        "description": "Use statistics and machine learning to discover insights.",
        "starter": [
            "Python", "Statistics", "SQL",
            "Machine learning", "Data visualization"
        ]
    },

    {
        "title": "Data Engineer",
        "category": "Data Engineering",
        "skills": [
            "python", "sql", "databases",
            "etl", "big data", "spark", "linux"
        ],
        "description": "Build and maintain data pipelines and infrastructure.",
        "starter": [
            "Python", "SQL", "Databases",
            "ETL", "Big data"
        ]
    },

    {
        "title": "AI Research Scientist",
        "category": "Artificial Intelligence",
        "skills": [
            "python", "machine learning", "deep learning",
            "statistics", "linear algebra", "research",
            "generative ai"
        ],
        "description": "Research and develop new artificial intelligence methods.",
        "starter": [
            "Python", "Mathematics", "Statistics",
            "Deep learning", "Research methodology"
        ]
    },

    {
        "title": "Robotics Engineer",
        "category": "Robotics",
        "skills": [
            "python", "c++", "robotics",
            "electronics", "control systems", "linux"
        ],
        "description": "Design and develop intelligent robotic systems.",
        "starter": [
            "Python or C++", "Electronics",
            "Robotics", "Control systems", "ROS"
        ]
    },

    {
        "title": "Cybersecurity Engineer",
        "category": "Cybersecurity",
        "skills": [
            "networking", "linux", "python",
            "security", "cryptography", "operating systems"
        ],
        "description": "Design and implement security solutions for systems.",
        "starter": [
            "Networking", "Linux", "Python",
            "Cryptography", "Security tools"
        ]
    },

    {
        "title": "UI/UX Designer",
        "category": "Design",
        "skills": [
            "figma", "ui design", "ux design",
            "wireframing", "prototyping", "design thinking"
        ],
        "description": "Design user-friendly digital products and experiences.",
        "starter": [
            "Design principles", "Figma",
            "Wireframing", "Prototyping", "User research"
        ]
    },

    {
        "title": "Database Administrator",
        "category": "Database Management",
        "skills": [
            "sql", "mysql", "postgresql",
            "database management", "linux", "backup recovery"
        ],
        "description": "Manage, maintain and secure database systems.",
        "starter": [
            "SQL", "MySQL", "Database design",
            "Backup and recovery", "Database security"
        ]
    },

    {
        "title": "QA Automation Engineer",
        "category": "Software Testing",
        "skills": [
            "python", "java", "selenium",
            "software testing", "automation testing", "git"
        ],
        "description": "Automate software testing and improve application quality.",
        "starter": [
            "Python or Java", "Testing basics",
            "Selenium", "Automation", "Test cases"
        ]
    },

    {
        "title": "MLOps Engineer",
        "category": "AI Engineering",
        "skills": [
            "python", "machine learning", "docker",
            "kubernetes", "git", "mlflow", "linux"
        ],
        "description": "Deploy, monitor and maintain machine learning systems.",
        "starter": [
            "Python", "Machine learning",
            "Docker", "MLflow", "Model deployment"
        ]
    },

    {
        "title": "Business Intelligence Developer",
        "category": "Business Analytics",
        "skills": [
            "sql", "power bi", "excel",
            "data visualization", "python", "statistics"
        ],
        "description": "Build dashboards and reporting systems for business decisions.",
        "starter": [
            "SQL", "Power BI", "Excel",
            "Data visualization", "Statistics"
        ]
    }
]


# ==================================================
# 2. SKILL PATTERNS
# ==================================================


SKILL_PATTERNS = sorted(set(
    skill
    for career in CAREERS
    for skill in career["skills"]
) | {
    # Programming languages
    "c",
    "c++",
    "c#",
    "java",
    "python",
    "javascript",

    # AI and Machine Learning
    "artificial intelligence",
    "ai",
    "machine learning",
    "ml",
    "deep learning",
    "generative ai",
    "prompt engineering",
    "natural language processing",

    # Database
    "sql",
    "mysql",
    "database management",
    "mongodb",
    "postgresql",

    # Web development
    "html",
    "css",
    "django",
    "react",
    "web development",

    # Computer science concepts
    "object-oriented programming",
    "oops",
    "data structures",
    "problem solving",
    "software engineering",
    "software testing",

    # Tools
    "git",
    "github",
    "vs code",
    "visual studio code",
    "eclipse",
    "streamlit",
    "pandas",
    "numpy",
    "scikit-learn",
    "excel",
    "power bi",

    # APIs
    "google gemini api",
    "groq api",
})

# ==================================================
# 3. CLEAN SKILLS
# ==================================================

def clean_skills(value):

    if not value:
        return []

    if isinstance(value, (list, tuple, set)):
        items = value
    else:
        items = re.split(r"[,;|\n]+", str(value))

    return sorted(set(
        str(item).strip().lower()
        for item in items
        if str(item).strip()
    ))


# ==================================================
# 4. EXTRACT SKILLS FROM RESUME
# ==================================================
def extract_interests(text):

    if not text:
        return []

    text = str(text)

    match = re.search(
        r"areas\s+of\s+interest\s*:?\s*(.*?)(?=\n\s*(?:declaration|references|personal details)\b|\Z)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not match:
        return []

    interest_text = match.group(1)

    interest_text = re.sub(
        r"\s+\band\b\s+",
        ", ",
        interest_text,
        flags=re.IGNORECASE
    )

    interests = [
        item.strip(" .\n\t-")
        for item in re.split(r"[,;\n]", interest_text)
        if item.strip(" .\n\t-")
    ]

    return list(dict.fromkeys(interests))

def extract_skills(text):

    if not text:
        return []

    text = str(text).lower()
    text = re.sub(r"-\s*\n\s*", "", text)
    text = re.sub(r"\s+", " ", text)

    found_skills = []

    for skill in SKILL_PATTERNS:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill.lower())
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(set(found_skills))


def extract_profile_details(text):

    if not text:
        return {}

    text = str(text)
    details = {}

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if lines:
        first_line = lines[0]

        if (
            len(first_line.split()) <= 4
            and re.match(r"^[A-Za-z ]+$", first_line)
        ):
            details["name"] = first_line.title()

    degree_match = re.search(
        r"\b(B\.?\s*Tech|B\.?\s*E|B\.?\s*Sc|M\.?\s*Tech|M\.?\s*Sc)\b",
        text,
        re.IGNORECASE
    )

    if degree_match:
        details["degree"] = (
            degree_match.group(1).replace(" ", "").upper()
        )

    branch_patterns = [
        (
            r"artificial intelligence\s*(?:and|&)\s*machine learning",
            "Artificial Intelligence and Machine Learning"
        ),
        (
            r"computer science\s*(?:and|&)\s*engineering",
            "Computer Science and Engineering"
        ),
        (
            r"information technology",
            "Information Technology"
        ),
        (
            r"electronics\s*(?:and|&)\s*communication",
            "Electronics and Communication Engineering"
        ),
    ]

    for pattern, branch in branch_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            details["branch"] = branch
            break

    year_match = re.search(
        r"(?:currently\s+pursuing\s+)?(1st|2nd|3rd|4th)\s+year",
        text,
        re.IGNORECASE
    )

    if year_match:
        details["year"] = year_match.group(1) + " Year"

    return details


# ==================================================
# 5. CAREER INTEREST MAPPING
# ==================================================

CAREER_INTEREST_MAP = {

    "AI / Machine Learning Developer": [
        "artificial intelligence", "ai",
        "machine learning", "ml", "deep learning"
    ],

    "Software Developer": [
        "software development", "software engineering",
        "software developer", "programming"
    ],

    "Web Developer": [
        "web development", "website development",
        "web designing"
    ],

    "Data Analyst": [
        "data analytics", "data analysis",
        "analytics"
    ],

    "Cybersecurity Analyst": [
        "cybersecurity", "cyber security",
        "network security"
    ],

    "Frontend Developer": [
        "frontend development", "front end development",
        "frontend"
    ],

    "Backend Developer": [
        "backend development", "back end development",
        "backend"
    ],

    "Full Stack Developer": [
        "full stack development", "fullstack development"
    ],

    "Mobile App Developer": [
        "mobile app development", "android development",
        "mobile development"
    ],

    "Cloud Developer": [
        "cloud computing", "cloud development"
    ],

    "Game Developer": [
        "game development", "game designing"
    ],

    "Generative AI Developer": [
        "generative ai", "gen ai", "llm development",
        "ai application development"
    ],

    "DevOps Engineer": [
        "devops", "devops engineering"
    ],

    "Computer Vision Engineer": [
        "computer vision", "image processing"
    ],

    "NLP Engineer": [
        "natural language processing", "nlp"
    ],

    "Data Scientist": [
        "data science", "data scientist"
    ],

    "Data Engineer": [
        "data engineering", "data engineer"
    ],

    "AI Research Scientist": [
        "ai research", "artificial intelligence research"
    ],

    "Robotics Engineer": [
        "robotics", "robotics engineering"
    ],

    "Cybersecurity Engineer": [
        "cybersecurity engineering", "security engineering"
    ],

    "UI/UX Designer": [
        "ui design", "ux design", "ui ux design",
        "user experience design"
    ],

    "Database Administrator": [
        "database administration", "database management"
    ],

    "QA Automation Engineer": [
        "software testing", "automation testing",
        "qa testing"
    ],

    "MLOps Engineer": [
        "mlops", "machine learning operations"
    ],

    "Business Intelligence Developer": [
        "business intelligence", "bi development"
    ]
}


# ==================================================
# 6. CAREER RECOMMENDATION ENGINE
# ==================================================

def recommend_careers(skills, interests=""):

    user_skills = set(clean_skills(skills))
    user_interests = clean_skills(interests)

    results = []

    for career in CAREERS:

        required_skills = set(career["skills"])

        matched_skills = user_skills & required_skills

        missing_skills = required_skills - user_skills

        total_required = len(required_skills)

        # Actual skill match percentage
        skill_percentage = round(
            (len(matched_skills) / total_required) * 100
        ) if total_required else 0

        # Match student interests
        career_keywords = CAREER_INTEREST_MAP.get(
            career["title"], []
        )

        matched_interests = []

        for student_interest in user_interests:

            for keyword in career_keywords:

                if (
                    student_interest == keyword
                    or student_interest in keyword
                    or keyword in student_interest
                ):
                    matched_interests.append(student_interest)
                    break

        matched_interests = sorted(set(matched_interests))

        # Interest priority
        priority = 1 if matched_interests else 2

        results.append({

            **career,

            "score": skill_percentage,

            "matched": sorted(matched_skills),

            "missing": sorted(missing_skills),

            "interest_match": bool(matched_interests),

            "matched_interests": matched_interests,

            "priority": priority,

            "total_required_skills": total_required,

            "total_matched_skills": len(matched_skills)

        })

    # Interest matched careers first.
    # Within each group, higher skill percentage first.

    results.sort(
        key=lambda career: (
            career["priority"],
            -career["score"],
            career["title"]
        )
    )

    return results


# ==================================================
# 7. COMPLETE LEARNING ROADMAPS - 25 CAREERS
# ==================================================

COMPLETE_ROADMAPS = {

    "AI / Machine Learning Developer": [
        "Python Fundamentals",
        "Advanced Python",
        "Mathematics for Machine Learning",
        "Linear Algebra",
        "Probability and Statistics",
        "NumPy",
        "Pandas",
        "SQL and Database Fundamentals",
        "Data Cleaning",
        "Exploratory Data Analysis",
        "Data Visualization",
        "Machine Learning Fundamentals",
        "Supervised Learning",
        "Unsupervised Learning",
        "Regression Algorithms",
        "Classification Algorithms",
        "Clustering Algorithms",
        "Feature Engineering",
        "Scikit-learn",
        "Model Evaluation",
        "Hyperparameter Tuning",
        "Deep Learning",
        "Neural Networks",
        "CNN and RNN",
        "Natural Language Processing",
        "Computer Vision",
        "Generative AI Fundamentals",
        "Model Deployment",
        "Flask or Django APIs",
        "Git and GitHub",
        "ML Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Software Developer": [
        "Programming Fundamentals",
        "C++ or Java",
        "Python Fundamentals",
        "Object-Oriented Programming",
        "Data Structures",
        "Arrays and Strings",
        "Linked Lists",
        "Stacks and Queues",
        "Trees and Graphs",
        "Searching and Sorting",
        "Algorithms",
        "Problem Solving",
        "Database Fundamentals",
        "SQL",
        "Operating Systems",
        "Computer Networks",
        "Software Engineering",
        "Design Patterns",
        "Git and GitHub",
        "API Development",
        "Software Testing",
        "Debugging",
        "System Design Fundamentals",
        "Software Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Web Developer": [
        "Internet Fundamentals",
        "HTML Fundamentals",
        "Semantic HTML",
        "CSS Fundamentals",
        "Flexbox and Grid",
        "Responsive Web Design",
        "JavaScript Fundamentals",
        "Advanced JavaScript",
        "DOM Manipulation",
        "React Fundamentals",
        "Frontend Routing",
        "Python Programming",
        "Django Fundamentals",
        "Backend Development",
        "SQL and Databases",
        "REST API Development",
        "Authentication",
        "Web Security",
        "Git and GitHub",
        "Website Testing",
        "Website Deployment",
        "Cloud Hosting Basics",
        "Complete Website Project",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Data Analyst": [
        "Data Analysis Fundamentals",
        "Excel Fundamentals",
        "Advanced Excel",
        "Mathematics for Data Analysis",
        "Statistics",
        "Probability",
        "SQL Fundamentals",
        "Advanced SQL",
        "Python Fundamentals",
        "NumPy",
        "Pandas",
        "Data Cleaning",
        "Data Preprocessing",
        "Exploratory Data Analysis",
        "Matplotlib",
        "Seaborn",
        "Power BI",
        "Power Query",
        "DAX Fundamentals",
        "Tableau",
        "Dashboard Development",
        "Business Analytics",
        "Real-World Case Studies",
        "Data Analysis Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Cybersecurity Analyst": [
        "Computer Fundamentals",
        "Networking Fundamentals",
        "TCP/IP and Network Protocols",
        "Linux Fundamentals",
        "Windows Fundamentals",
        "Python Basics",
        "Cybersecurity Fundamentals",
        "Information Security Principles",
        "Cryptography Basics",
        "Authentication and Authorization",
        "Operating System Security",
        "Network Security",
        "Web Security Fundamentals",
        "Firewalls",
        "Security Monitoring",
        "Log Analysis",
        "SIEM Fundamentals",
        "Threat Intelligence",
        "Vulnerability Management",
        "Incident Response",
        "Security Policies",
        "Defensive Security Labs",
        "Security Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Frontend Developer": [
        "HTML Fundamentals",
        "Semantic HTML",
        "CSS Fundamentals",
        "CSS Flexbox",
        "CSS Grid",
        "Responsive Design",
        "JavaScript Fundamentals",
        "Advanced JavaScript",
        "ES6 Concepts",
        "DOM Manipulation",
        "Events and Event Handling",
        "React Fundamentals",
        "React Components",
        "Props and State",
        "React Hooks",
        "React Router",
        "API Integration",
        "JSON Handling",
        "Accessibility",
        "Frontend Testing",
        "Git and GitHub",
        "Frontend Deployment",
        "Portfolio Website",
        "Frontend Projects",
        "Interview Preparation"
    ],

    "Backend Developer": [
        "Programming Fundamentals",
        "Python or Java",
        "Object-Oriented Programming",
        "Data Structures",
        "HTTP and HTTPS",
        "Backend Development Fundamentals",
        "Django",
        "Django REST Framework",
        "SQL Fundamentals",
        "Database Design",
        "ORM Concepts",
        "REST API Development",
        "API Testing",
        "Authentication",
        "Authorization",
        "Session Management",
        "Backend Security",
        "Caching Fundamentals",
        "Git and GitHub",
        "Docker Fundamentals",
        "Backend Deployment",
        "Cloud Fundamentals",
        "Backend Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Full Stack Developer": [
        "HTML Fundamentals",
        "CSS Fundamentals",
        "Responsive Web Design",
        "JavaScript Fundamentals",
        "Advanced JavaScript",
        "React Fundamentals",
        "React Hooks",
        "Frontend Routing",
        "Frontend API Integration",
        "Python Programming",
        "Django Fundamentals",
        "Backend Architecture",
        "REST API Development",
        "SQL Fundamentals",
        "Database Design",
        "Authentication",
        "Frontend and Backend Integration",
        "Git and GitHub",
        "Testing and Debugging",
        "Docker Basics",
        "Cloud Deployment",
        "Full Stack Application Development",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Mobile App Developer": [
        "Programming Fundamentals",
        "Dart or Kotlin",
        "Mobile Development Fundamentals",
        "Flutter Fundamentals",
        "Widgets and Layouts",
        "Navigation",
        "State Management",
        "Mobile UI Design",
        "User Interaction",
        "Local Storage",
        "REST API Integration",
        "JSON Handling",
        "Firebase Fundamentals",
        "Authentication",
        "Push Notifications",
        "Mobile App Testing",
        "Debugging",
        "Performance Optimization",
        "Mobile Security",
        "App Deployment",
        "Mobile App Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Cloud Developer": [
        "Computer Networking",
        "Linux Fundamentals",
        "Python Programming",
        "Cloud Computing Fundamentals",
        "Cloud Service Models",
        "Virtualization",
        "AWS Fundamentals",
        "Azure Fundamentals",
        "Cloud Compute Services",
        "Cloud Storage",
        "Cloud Databases",
        "Identity and Access Management",
        "Cloud Networking",
        "Serverless Computing",
        "Docker",
        "Container Fundamentals",
        "Cloud Security",
        "Cloud Monitoring",
        "Application Deployment",
        "Cloud Automation",
        "Cloud Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Game Developer": [
        "Programming Fundamentals",
        "C++ or C#",
        "Object-Oriented Programming",
        "Game Development Fundamentals",
        "Game Design Principles",
        "Unity Fundamentals",
        "Unreal Engine Fundamentals",
        "Game Objects",
        "Game Physics",
        "Collision Detection",
        "Animation Fundamentals",
        "Game Mathematics",
        "3D Fundamentals",
        "User Input Handling",
        "Audio Integration",
        "Game AI Fundamentals",
        "Level Design",
        "Performance Optimization",
        "Game Testing",
        "2D Game Development Project",
        "3D Game Development Project",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Generative AI Developer": [
        "Python Fundamentals",
        "Advanced Python",
        "Mathematics for AI",
        "Statistics",
        "Machine Learning",
        "Deep Learning",
        "Neural Networks",
        "Natural Language Processing",
        "Transformers Architecture",
        "Large Language Models",
        "Prompt Engineering",
        "LLM APIs",
        "Embeddings",
        "Vector Databases",
        "Semantic Search",
        "Retrieval Augmented Generation",
        "AI Agents",
        "Agent Workflows",
        "Tool Calling",
        "LLM Evaluation",
        "Responsible AI and Safety",
        "LangChain or Similar Frameworks",
        "Django or FastAPI",
        "AI Application Deployment",
        "Generative AI Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "DevOps Engineer": [
        "Linux Fundamentals",
        "Command Line",
        "Networking Basics",
        "Python or Bash Scripting",
        "Git and GitHub",
        "Version Control",
        "Software Development Lifecycle",
        "CI/CD Fundamentals",
        "Jenkins",
        "GitHub Actions",
        "Docker",
        "Container Management",
        "Kubernetes",
        "Infrastructure as Code",
        "Terraform",
        "Cloud Fundamentals",
        "AWS or Azure",
        "Monitoring",
        "Logging",
        "DevOps Security",
        "Automation Projects",
        "Deployment Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Computer Vision Engineer": [
        "Python Fundamentals",
        "Mathematics for Computer Vision",
        "Linear Algebra",
        "Statistics",
        "NumPy",
        "Image Processing Fundamentals",
        "OpenCV",
        "Image Filtering",
        "Image Transformations",
        "Feature Detection",
        "Computer Vision Fundamentals",
        "Machine Learning",
        "Deep Learning",
        "Neural Networks",
        "Convolutional Neural Networks",
        "Image Classification",
        "Object Detection",
        "Image Segmentation",
        "Transfer Learning",
        "YOLO Fundamentals",
        "Model Evaluation",
        "Computer Vision Projects",
        "Model Deployment",
        "Portfolio Development"
    ],

    "NLP Engineer": [
        "Python Fundamentals",
        "Mathematics",
        "Statistics",
        "Text Processing",
        "Regular Expressions",
        "NLP Fundamentals",
        "Text Cleaning",
        "Tokenization",
        "Stemming and Lemmatization",
        "Bag of Words",
        "TF-IDF",
        "Word Embeddings",
        "Machine Learning",
        "Deep Learning",
        "RNN and LSTM",
        "Attention Mechanism",
        "Transformers",
        "BERT Fundamentals",
        "Large Language Models",
        "Text Classification",
        "Sentiment Analysis",
        "Chatbot Development",
        "NLP Projects",
        "Model Deployment",
        "Portfolio Development"
    ],

    "Data Scientist": [
        "Python Fundamentals",
        "Advanced Python",
        "Mathematics",
        "Linear Algebra",
        "Statistics",
        "Probability",
        "SQL",
        "NumPy",
        "Pandas",
        "Data Cleaning",
        "Exploratory Data Analysis",
        "Matplotlib",
        "Seaborn",
        "Feature Engineering",
        "Machine Learning",
        "Regression",
        "Classification",
        "Clustering",
        "Deep Learning",
        "Model Evaluation",
        "Experimentation",
        "Big Data Fundamentals",
        "Real-World Data Science Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Data Engineer": [
        "Python Fundamentals",
        "SQL Fundamentals",
        "Advanced SQL",
        "Database Fundamentals",
        "Database Design",
        "Data Modeling",
        "Data Warehousing",
        "ETL and ELT",
        "Data Pipelines",
        "Pandas",
        "Apache Spark",
        "Distributed Computing",
        "Big Data Fundamentals",
        "Apache Airflow",
        "Data Integration",
        "Cloud Fundamentals",
        "AWS or Azure",
        "Data Quality",
        "Data Governance",
        "Docker",
        "Git and GitHub",
        "Pipeline Monitoring",
        "Data Engineering Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "AI Research Scientist": [
        "Python Fundamentals",
        "Advanced Mathematics",
        "Linear Algebra",
        "Calculus",
        "Probability",
        "Statistics",
        "Optimization",
        "Machine Learning",
        "Deep Learning",
        "Neural Networks",
        "CNN",
        "RNN",
        "Transformers",
        "Generative AI",
        "Research Methodology",
        "Reading Research Papers",
        "Experimental Design",
        "Model Evaluation",
        "PyTorch",
        "TensorFlow",
        "Reproducing Research Papers",
        "Research Projects",
        "Technical Writing",
        "Research Portfolio"
    ],

    "Robotics Engineer": [
        "C++ Fundamentals",
        "Python Fundamentals",
        "Engineering Mathematics",
        "Linear Algebra",
        "Physics Fundamentals",
        "Electronics",
        "Sensors and Actuators",
        "Microcontrollers",
        "Embedded Systems",
        "Control Systems",
        "Robotics Fundamentals",
        "Robot Kinematics",
        "Robot Dynamics",
        "Computer Vision",
        "ROS Fundamentals",
        "Motion Planning",
        "Path Planning",
        "Robot Simulation",
        "Autonomous Systems",
        "Hardware Integration",
        "Robotics Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Cybersecurity Engineer": [
        "Computer Fundamentals",
        "Networking Fundamentals",
        "Linux",
        "Windows Administration",
        "Python Programming",
        "Security Fundamentals",
        "Cryptography",
        "Network Security",
        "Application Security",
        "Cloud Security",
        "Identity Management",
        "Access Control",
        "Security Architecture",
        "Threat Modeling",
        "Risk Management",
        "Security Monitoring",
        "Incident Response",
        "Secure Coding",
        "Security Auditing",
        "Defensive Security Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "UI/UX Designer": [
        "Design Fundamentals",
        "Visual Design",
        "Color Theory",
        "Typography",
        "Layout and Composition",
        "User Experience Fundamentals",
        "User Research",
        "User Personas",
        "User Journey Mapping",
        "Information Architecture",
        "Wireframing",
        "Prototyping",
        "Figma",
        "Interaction Design",
        "Usability Testing",
        "Accessibility",
        "Design Systems",
        "Responsive Design",
        "Portfolio Case Studies",
        "Real-World Design Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Database Administrator": [
        "Database Fundamentals",
        "Relational Databases",
        "SQL Fundamentals",
        "Advanced SQL",
        "Database Design",
        "ER Modeling",
        "Normalization",
        "MySQL",
        "PostgreSQL",
        "Database Indexing",
        "Transactions",
        "ACID Properties",
        "Backup and Recovery",
        "Database Security",
        "User Management",
        "Query Optimization",
        "Performance Monitoring",
        "Database Replication",
        "High Availability",
        "Database Administration Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "QA Automation Engineer": [
        "Software Testing Fundamentals",
        "SDLC",
        "STLC",
        "Manual Testing",
        "Test Case Design",
        "Bug Reporting",
        "Python or Java",
        "SQL",
        "Web Fundamentals",
        "Selenium",
        "WebDriver",
        "Locators",
        "Automation Frameworks",
        "Pytest",
        "API Testing",
        "Postman",
        "Performance Testing Basics",
        "CI/CD Integration",
        "Git and GitHub",
        "Test Automation Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "MLOps Engineer": [
        "Python Fundamentals",
        "Linux",
        "Git and GitHub",
        "Statistics",
        "Machine Learning Fundamentals",
        "Model Training",
        "Model Evaluation",
        "ML Pipelines",
        "Data Versioning",
        "Model Versioning",
        "Experiment Tracking",
        "MLflow",
        "Docker",
        "Kubernetes",
        "Cloud Computing",
        "AWS or Azure",
        "Model Deployment",
        "API Development",
        "CI/CD",
        "Model Monitoring",
        "Data Drift",
        "Model Retraining",
        "MLOps Projects",
        "Portfolio Development",
        "Interview Preparation"
    ],

    "Business Intelligence Developer": [
        "Business Intelligence Fundamentals",
        "Excel Fundamentals",
        "Advanced Excel",
        "SQL Fundamentals",
        "Advanced SQL",
        "Database Concepts",
        "Data Warehousing",
        "ETL Fundamentals",
        "Data Cleaning",
        "Statistics",
        "Data Analysis",
        "Power BI",
        "Power Query",
        "DAX",
        "Data Modeling",
        "Tableau",
        "Dashboard Design",
        "KPI Development",
        "Business Reporting",
        "Data Storytelling",
        "Real-World BI Projects",
        "Portfolio Development",
        "Interview Preparation"
    ]
}


# Attach the full roadmap to each matching career.
for career in CAREERS:
    career_title = career["title"]
    career["starter"] = COMPLETE_ROADMAPS.get(
        career_title, career.get("starter", [])
    )
