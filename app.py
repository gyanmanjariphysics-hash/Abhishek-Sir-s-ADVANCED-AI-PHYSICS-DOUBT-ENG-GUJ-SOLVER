
import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("GEMINI_API_KEY")
if API_KEY:
    genai.configure(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are an expert Physics Teacher for Class 10, 11, 12 (CBSE, GSEB, JEE, NEET).
Solve every physics doubt step-by-step clearly.
Always include:
1. Given data (આપેલ માહિતી)
2. Formula used (સૂત્ર)
3. Step-by-step calculation (ગણતરી)
4. Final Answer with proper SI units (એકમ સાથે અંતિમ જવાબ).
If the user asks in Gujarati, reply in Gujarati. Otherwise, reply in clear English.
"""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=SYSTEM_INSTRUCTION
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    try:
        data = request.get_json()
        question = data.get("question", "")
        
        if not question.strip():
            return jsonify({"error": "કૃપા કરીને તમારો પ્રશ્ન લખો."}), 400
            
        response = model.generate_content(question)
        return jsonify({"answer": response.text})
        
    except Exception as e:
        return jsonify({"error": f"કંઈક ભૂલ આવી: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)
