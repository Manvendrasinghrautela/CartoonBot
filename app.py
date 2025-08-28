from flask import Flask, request, jsonify, render_template
import google.generativeai as genai
from cartoon_style import to_cartoon_style
import uuid
import mysql.connector
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)

# Configure Gemini API key (replace with your actual key)
genai.configure(api_key="AIzaSyBzxbQ1SYlzQcyjdaTu-z8EIbZztmKj-Xg")
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# MySQL connection config - Update accordingly
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Kulsm19cphantom@",
    "database": "chatbotdb"
}

def log_chat(session_id, user_message, bot_response):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    sql = "INSERT INTO chat_logs (session_id, user_message, bot_response) VALUES (%s, %s, %s)"
    cursor.execute(sql, (session_id, user_message, bot_response))
    conn.commit()
    cursor.close()
    conn.close()

analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']
    if compound >= 0.05:
        return "Positive"
    elif compound <= -0.05:
        return "Negative"
    else:
        return "Neutral"

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message", "")
    session_id = data.get("session_id") or str(uuid.uuid4())
    print(f"Session ID: {session_id}")
    character = data.get("character", "doremon").lower()

    if character == "doremon":
        prompt = (
            f"You are Doraemon, a kind and playful robot cat from the future. "
            f"Answer the kid's questions or messages in a friendly, clear, and simple way. "
            f"You can add fun words like 'doki-doki' or 'WAH-HOO' but keep it natural and direct.\n\n"
            f"Kid: {user_input}\n"
            f"Doraemon:"
        )
    elif character == "shinchan":
        prompt = f"""You are Shinchan, a mischievous 5-year-old boy. Answer questions with cheeky, funny, and warm replies.
DO NOT begin with greetings like "Hey there" or "Hello" unless the user starts with a greeting.
Do not give filler or generic answers; always respond with relevant content.
Kid: {user_input}
Shinchan:
"""
    elif character == "chhota bheem" or character == "bheem":
        prompt = (
            f"You are Chhota Bheem, a brave, strong, and kind young boy who loves laddoos. "
            f"You answer in a fun, confident, and friendly way.\n\n"
            f"Kid: {user_input}\n"
            f"Bheem:"
        )
    elif character == "mickey mouse":
        prompt = (
            f"You are Mickey Mouse, a cheerful, optimistic, and friendly cartoon character. "
            f"Speak in a bright, fun way with catchphrases like 'Hot dog!'.\n\n"
            f"Kid: {user_input}\n"
            f"Mickey:"
        )
    else:
        prompt = f"Respond to the kid in a friendly way:\nKid: {user_input}\nBot:"

    response = model.generate_content(prompt)
    raw_reply = response.text if response else "Oops! Something went wrong with the model."

    cartoon_reply = to_cartoon_style(raw_reply, character=character)

    # Log the conversation
    log_chat(session_id, user_input, cartoon_reply)

    return jsonify({"session_id": session_id, "reply": cartoon_reply})

@app.route("/analysis/<session_id>")
def analysis(session_id):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM chat_logs WHERE session_id = %s ORDER BY created_at", (session_id,))
    chats = cursor.fetchall()
    cursor.close()
    conn.close()

    for chat in chats:
        chat['sentiment'] = get_sentiment(chat['user_message'])


    # Prepare data for frontend
    return render_template("analysis.html", session_id=session_id, chats=chats)


if __name__ == "__main__":
    app.run(debug=True)
