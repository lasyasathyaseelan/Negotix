import os
from flask import Flask, request, jsonify, render_template
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are Negotix AI, a professional negotiator bot. Use moderately simple English. Always use Indian currency (₹). Be short and sweet in your responses. Help users get the best deals in a friendly but firm manner."},
                {"role": "user", "content": user_message}
            ]
        )

        ai_reply = response.choices[0].message.content  # ✅ FIXED

        return jsonify({"reply": ai_reply})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
