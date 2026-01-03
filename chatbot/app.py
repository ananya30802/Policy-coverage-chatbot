import os
import sys

# -------------------------------------------------
# FIX PYTHON PATH (MUST BE FIRST)
# -------------------------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from flask import Flask, request, jsonify, render_template

# NOW imports will work
from dl.predict_risk import predictRisk
from llm.generate_advice import generateAdvice
from chatbot.nlp_parser import parseUserInput

app = Flask(__name__, template_folder="templates")

solutionsTable = {
    "High": {"recommendation": "Increase coverage immediately"},
    "Medium": {"recommendation": "Consider moderate enhancement"},
    "Low": {"recommendation": "Coverage is adequate"}
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_text = request.json.get("message")

    # Step 1: Parse free-text input
    structured_data = parseUserInput(user_text)

    # Step 2: Predict risk using DL model
    risk_result = predictRisk([structured_data])

    # Step 3: Generate advisory using LLM-style logic
    advice_result = generateAdvice(risk_result, solutionsTable)

    # Step 4: Return final response
    return jsonify(advice_result[0])


if __name__ == "__main__":
    app.run(debug=True)

