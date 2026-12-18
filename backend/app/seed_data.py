"""Data seeder script for generating sample library records."""

import random
from typing import List

# Sample categories
CATEGORIES = [
    "Computer Science",
    "Programming",
    "Artificial Intelligence",
    "Machine Learning",
    "Data Science",
    "Web Development",
    "Mathematics",
    "Physics",
    "Chemistry",
    "Biology",
    "Business",
    "Management",
    "History",
    "Literature",
    "Philosophy",
    "Psychology",
    "Economics",
    "Statistics",
    "Database Systems",
    "Cybersecurity"
]

# Sample authors (fictional)
AUTHORS = [
    "Dr. Elena Marchetti",
    "Prof. Marcus Chen",
    "Dr. Aisha Patel",
    "Prof. James Richardson",
    "Dr. Sophia Ivanova",
    "Prof. David Kim",
    "Dr. Yuki Tanaka",
    "Prof. Sarah Williams",
    "Dr. Roberto Santos",
    "Prof. Fatima Al-Rashid",
    "Dr. Oliver Johnson",
    "Prof. Priya Sharma",
    "Dr. Liam Connor",
    "Prof. Isabella Rossi",
    "Dr. Kenji Yamamoto",
    "Prof. Maria Svensson",
    "Dr. Ahmed Hassan",
    "Prof. Charlotte Bennett",
    "Dr. Arjun Mehta",
    "Prof. Natalia Petrov"
]

# Sample book title templates
TITLE_TEMPLATES = {
    "Computer Science": [
        "Introduction to Computer Systems",
        "Computer Architecture Fundamentals",
        "Digital Logic Design Principles",
        "Operating Systems Theory",
        "Computer Networks Essentials"
    ],
    "Programming": [
        "Programming Basics for Beginners",
        "Learn to Code with Python",
        "JavaScript Fundamentals",
        "C++ Programming Patterns",
        "Clean Code Practices"
    ],
    "Artificial Intelligence": [
        "Introduction to Artificial Intelligence",
        "Machine Learning Fundamentals",
        "Neural Networks Explained",
        "AI for Everyone",
        "Deep Learning Foundations"
    ],
    "Machine Learning": [
        "Machine Learning Complete Guide",
        "Hands-on ML with Python",
        "Data Science with ML",
        "Prediction Models Explained",
        "ML Algorithms Demystified"
    ],
    "Data Science": [
        "Practical Data Science",
        "Statistical Analysis for Data",
        "Data Visualization Techniques",
        "Big Data Fundamentals",
        "Data Analysis with Python"
    ],
    "Web Development": [
        "Modern Web Development",
        "HTML and CSS Handbook",
        "JavaScript for Web Apps",
        "Responsive Design Patterns",
        "Full Stack Web Development"
    ],
    "Mathematics": [
        "Calculus Made Easy",
        "Linear Algebra Explained",
        "Probability Theory Basics",
        "Discrete Mathematics",
        "Mathematical Proofs"
    ],
    "Physics": [
        "Modern Physics Principles",
        "Quantum Mechanics Introduction",
        "Thermodynamics Fundamentals",
        "Electromagnetism Explained",
        "Astrophysics Overview"
    ],
    "Chemistry": [
        "General Chemistry Fundamentals",
        "Organic Chemistry Basics",
        "The Periodic Table",
        "Chemistry in Everyday Life",
        "Analytical Chemistry Methods"
    ],
    "Biology": [
        "Cell Biology Essentials",
        "Genetics and Evolution",
        "Ecology Principles",
        "Human Anatomy Basics",
        "Molecular Biology"
    ],
    "Business": [
        "Business Fundamentals",
        "Project Management Essentials",
        "Marketing Strategies",
        "Business Communication",
        "Entrepreneurship Guide"
    ],
    "Management": [
        "Leadership Skills",
        "Team Management",
        "Strategic Planning",
        "Operations Management",
        "Decision Making Processes"
    ],
    "History": [
        "World History Survey",
        "Modern History Perspectives",
        "Ancient Civilizations",
        "History of Science",
        "Economic History"
    ],
    "Literature": [
        "Shakespeare's Greatest Works",
        "Modern Literature Anthology",
        "Poetry Appreciation",
        "Short Stories Collection",
        "Literary Criticism"
    ],
    "Philosophy": [
        "Introduction to Philosophy",
        "Ethics in Modern Times",
        "Logic and Reasoning",
        "Philosophy of Mind",
        "Existentialism Explained"
    ],
    "Psychology": [
        "Psychology Principles",
        "Cognitive Psychology",
        "Developmental Psychology",
        "Social Psychology Basics",
        "Behavioral Science"
    ],
    "Economics": [
        "Microeconomics Simplified",
        "Macroeconomics Essentials",
        "Economic Policy Analysis",
        "Financial Markets",
        "Behavioral Economics"
    ],
    "Statistics": [
        "Statistics for Everyone",
        "Data Analysis Techniques",
        "Hypothesis Testing",
        "Statistical Models",
        "Probability and Statistics"
    ],
    "Database Systems": [
        "Database Design Principles",
        "SQL Fundamentals",
        "NoSQL Databases",
        "Data Modeling",
        "Database Administration"
    ],
    "Cybersecurity": [
        "Cybersecurity Basics",
        "Network Security",
        "Ethical Hacking",
        "Digital Forensics",
        "Information Protection"
    ]
}

# Sample descriptions
DESCRIPTIONS = [
    "A comprehensive guide covering the fundamental concepts and practical applications of this subject. Perfect for students and professionals looking to expand their knowledge.",
    "This book provides a thorough introduction to the topic with real-world examples and exercises. Ideal for beginners starting their learning journey.",
    "Detailed exploration of core principles with case studies and practical implementations. Written by experts in the field for maximum clarity.",
    "Complete reference guide with step-by-step instructions and best practices. Includes downloadable resources and code examples.",
    "Accessible introduction to complex topics with clear explanations and visual aids. Perfect for self-study and classroom use.",
    "Practical approach to learning with hands-on projects and exercises. Covers both theory and application.",
    "Updated edition with the latest developments in the field. Includes new chapters on emerging topics and technologies.",
    "Authoritative text combining academic rigor with practical relevance. Suitable for both students and industry professionals.",
    "Comprehensive coverage with clear explanations and worked examples. Includes practice problems and solutions.",
    "Foundational text that builds understanding from basics to advanced concepts. Well-suited for undergraduate courses."
]


LOCATIONS = [
    ("Main Library", "First Floor", "General Collections", None, "01"),
    ("Main Library", "First Floor", "Computer Science", "A-01", "05"),
    ("Main Library", "Second Floor", "Science Section", "B-03", "12"),
    ("Main Library", "Second Floor", "Business Section", "C-01", "08"),
    ("Main Library", "Third Floor", "Reference", None, "01"),
    ("Study Center", "Ground Floor", "Periodicals", None, "03"),
    ("Technology Hub", "First Floor", "IT Resources", "T-02", "15"),
    ("Main Library", "Basement", "Archives", None, "01"),
    ("Science Wing", "Second Floor", "Laboratory", "S-01", "22"),
    ("Community Library", "Ground Floor", "Fiction", None, "05"),
]


def generate_book_title(category: str) -> str:
    """Generate a book title for a category."""
    base_titles = TITLE_TEMPLATES.get(category, ["Introduction to " + category])
    return random.choice(base_titles)


def generate_description() -> str:
    """Generate a book description."""
    return random.choice(DESCRIPTIONS)


def generate_isbn() -> str:
    """Generate a fake ISBN for sample records."""
    return f"978-{random.randint(100, 999)}-{random.randint(1000000, 9999999)}"


def generate_publication_year() -> int:
    """Generate a publication year."""
    return random.randint(2015, 2024)


def generate_books(count: int = 500) -> List[dict]:
    """Generate sample book records."""
    books = []

    for i in range(count):
        category = random.choice(CATEGORIES)
        location = random.choice(LOCATIONS)

        book = {
            "title": generate_book_title(category),
            "description": generate_description(),
            "authors": [random.choice(AUTHORS)],
            "categories": [category],
            "publisher": f"{random.choice(['Academic Press', 'Global Books', 'Tech Publishing', 'Learning House', 'Insight Publishers'])}",
            "publication_year": generate_publication_year(),
            "isbn": generate_isbn() if random.random() > 0.3 else None,  # 70% have ISBN
            "availability": random.choice(["Available", "Issued", "Available", "Available"]),  # 60% available
            "is_sample": True,
            "location_building": location[0],
            "location_floor": location[1],
            "location_section": location[2],
            "location_rack": location[3],
            "location_shelf": location[4],
        }
        books.append(book)

    return books


if __name__ == "__main__":
    # Print sample data for testing
    sample_books = generate_books(5)
    for book in sample_books:
        print(f"\nTitle: {book['title']}")
        print(f"Author: {book['authors']}")
        print(f"Category: {book['categories']}")
        print(f"Status: {book['availability']}")