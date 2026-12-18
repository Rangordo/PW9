
# ============================================================
# CYBERNEWS - FLASK APPLICATION
# ============================================================

# IMPORTS
from flask import Flask, render_template


# CONFIGURATION
app = Flask(__name__)


# SAMPLE CONTENT
# All articles are fictional demonstration content.

SAMPLE_ARTICLES = [
    {
        "id": 1,
        "category": "Malware",
        "headline": "Understanding Modern Ransomware Attacks",
        "description": "An introduction to ransomware techniques and defensive security measures.",
        "source": "CyberNews Demo Desk"
    },
    {
        "id": 2,
        "category": "Cyber Attacks",
        "headline": "How Phishing Attacks Target Organizations",
        "description": "Explore common phishing methods and ways to recognize suspicious messages.",
        "source": "CyberNews Demo Desk"
    },
    {
        "id": 3,
        "category": "Data Breaches",
        "headline": "Understanding Data Breach Prevention",
        "description": "Learn how organizations can protect sensitive information.",
        "source": "CyberNews Demo Desk"
    },
    {
        "id": 4,
        "category": "Network Security",
        "headline": "Fundamentals of Network Monitoring",
        "description": "An overview of network monitoring and suspicious traffic detection.",
        "source": "CyberNews Demo Desk"
    },
    {
        "id": 5,
        "category": "AI Security",
        "headline": "Artificial Intelligence and Cybersecurity",
        "description": "Explore security opportunities and challenges associated with AI.",
        "source": "CyberNews Demo Desk"
    },
    {
        "id": 6,
        "category": "Vulnerabilities",
        "headline": "Why Security Updates Matter",
        "description": "Understand the importance of vulnerability management and patching.",
        "source": "CyberNews Demo Desk"
    }
]


# ROUTES

@app.route("/")
def home():
    return render_template(
        "index.html",
        articles=SAMPLE_ARTICLES
    )


# MAIN
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
