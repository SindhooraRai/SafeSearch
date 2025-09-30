from flask import Flask, render_template, request, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)

# Store alerts (can be saved to file)
try:
    with open('alerts.json', 'r') as f:
        alerts = json.load(f)
except:
    alerts = []

# List of risky words by risk level
risky_words = {
    "low": ["sad", "lonely", "unhappy"],
    "medium": ["depressed", "hopeless"],
    "high": ["suicide", "kill myself", "self-harm"]
}

# Resource links for each risk level
resources = {
    "high": "https://www.iasp.info/resources/Crisis-Centres/",
    "medium": "https://www.mentalhealth.gov/",
    "low": "https://www.psychologytoday.com/us/basics/stress"
}

# Colors for risk levels
colors = {
    "high": "red",
    "medium": "orange",
    "low": "green"
}

# Render Teen Input Page
@app.get("/")
def home():
    return render_template("teen.html")

# Handle Teen Search Submission
@app.post("/submit_search")
def submit_search():
    search_term = request.form['search_term'].lower()  # Get input and convert to lowercase

    risk_level = "low"  # default
    # Determine risk level
    for level, words in risky_words.items():
        if any(word in search_term for word in words):
            risk_level = level
            break

    # Save alert
    alert = {
        "term": search_term,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "level": risk_level
    }
    alerts.append(alert)

    # Save to alerts.json
    with open('alerts.json', 'w') as f:
        json.dump(alerts, f)

    return redirect(url_for('parent_dashboard'))

# Parent Dashboard to see alerts
@app.get("/parent")
def parent_dashboard():
    return render_template("parent.html", alerts=alerts, resources=resources, colors=colors)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
