
# ============================================================
# CYBERNEWS - DATABASE MANAGEMENT
# ============================================================

# IMPORTS

import sqlite3

from pathlib import Path


# CONFIGURATION

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "instance" / "cybernews.db"


# SAMPLE ARTICLES
# All articles are fictional demonstration content.

SAMPLE_ARTICLES = [
    {
        "category": "Malware",
        "headline": "Understanding Modern Ransomware Attacks",
        "description": "An introduction to ransomware techniques and defensive security measures.",
        "content": (
            "Ransomware is a type of malicious software that prevents "
            "users from accessing their files or systems. "
            "Understanding common attack methods is important for "
            "developing effective security measures.\n\n"
            "Organizations can reduce their exposure through regular "
            "backups, security updates, access controls and employee "
            "security awareness."
        ),
        "source": "CyberNews Demo Desk",
        "is_featured": 1
    },
    {
        "category": "Cyber Attacks",
        "headline": "How Phishing Attacks Target Organizations",
        "description": "Explore common phishing methods and ways to recognize suspicious messages.",
        "content": (
            "Phishing attacks attempt to trick users into revealing "
            "sensitive information or performing unsafe actions.\n\n"
            "Organizations can reduce these risks through security "
            "awareness training, multi-factor authentication and "
            "email filtering."
        ),
        "source": "CyberNews Demo Desk",
        "is_featured": 0
    },
    {
        "category": "Data Breaches",
        "headline": "Understanding Data Breach Prevention",
        "description": "Learn how organizations can protect sensitive information.",
        "content": (
            "A data breach occurs when information is accessed, "
            "disclosed or exposed without authorization.\n\n"
            "Appropriate access controls, encryption, monitoring and "
            "security policies help protect sensitive information."
        ),
        "source": "CyberNews Demo Desk",
        "is_featured": 0
    },
    {
        "category": "Network Security",
        "headline": "Fundamentals of Network Monitoring",
        "description": "An overview of network monitoring and suspicious traffic detection.",
        "content": (
            "Network monitoring helps administrators understand "
            "network activity and identify unusual communication.\n\n"
            "Monitoring tools can provide valuable information "
            "for detecting suspicious traffic and investigating "
            "security incidents."
        ),
        "source": "CyberNews Demo Desk",
        "is_featured": 0
    },
    {
        "category": "AI Security",
        "headline": "Artificial Intelligence and Cybersecurity",
        "description": "Explore security opportunities and challenges associated with AI.",
        "content": (
            "Artificial intelligence can support security monitoring, "
            "threat analysis and automated detection.\n\n"
            "However, AI systems can also introduce security risks "
            "related to data protection, manipulation and misuse."
        ),
        "source": "CyberNews Demo Desk",
        "is_featured": 0
    },
    {
        "category": "Vulnerabilities",
        "headline": "Why Security Updates Matter",
        "description": "Understand the importance of vulnerability management and patching.",
        "content": (
            "Software vulnerabilities can expose systems to security "
            "risks when they remain unpatched.\n\n"
            "Regular updates, vulnerability assessments and "
            "appropriate patch management help reduce exposure."
        ),
        "source": "CyberNews Demo Desk",
        "is_featured": 0
    }
]


# DATABASE CONNECTION

def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


# DATABASE INITIALIZATION

def init_db():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = get_db_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS articles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                headline TEXT NOT NULL,
                description TEXT NOT NULL,
                content TEXT NOT NULL,
                source TEXT NOT NULL,
                published_at TEXT,
                is_featured INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        article_count = connection.execute(
            "SELECT COUNT(*) FROM articles"
        ).fetchone()[0]

        if article_count == 0:

            for article in SAMPLE_ARTICLES:

                connection.execute("""
                    INSERT INTO articles (
                        category,
                        headline,
                        description,
                        content,
                        source,
                        published_at,
                        is_featured
                    )
                    VALUES (?, ?, ?, ?, ?, NULL, ?)
                """, (
                    article["category"],
                    article["headline"],
                    article["description"],
                    article["content"],
                    article["source"],
                    article["is_featured"]
                ))

        connection.commit()

    finally:
        connection.close()


# ARTICLE QUERIES

def get_all_articles():

    connection = get_db_connection()

    try:
        articles = connection.execute("""
            SELECT *
            FROM articles
            ORDER BY id ASC
        """).fetchall()

        return articles

    finally:
        connection.close()


def get_article_by_id(article_id):

    connection = get_db_connection()

    try:
        article = connection.execute("""
            SELECT *
            FROM articles
            WHERE id = ?
        """, (article_id,)).fetchone()

        return article

    finally:
        connection.close()


def get_featured_article():

    connection = get_db_connection()

    try:
        article = connection.execute("""
            SELECT *
            FROM articles
            WHERE is_featured = 1
            LIMIT 1
        """).fetchone()

        return article

    finally:
        connection.close()


# MAIN

if __name__ == "__main__":

    init_db()

    articles = get_all_articles()

    print("CyberNews database initialized.")
    print(f"Database location: {DB_PATH}")
    print(f"Articles available: {len(articles)}")

    for article in articles:
        print(f"{article['id']}: {article['headline']}")
