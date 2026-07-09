from flask import Flask, render_template, request

app = Flask(__name__)

responses = {
    "hello": "Hello! 👋 How can I help you today?",
    "hi": "Hi! Ask me anything about Artificial Intelligence.",
    "what is ai": "Artificial Intelligence (AI) is the simulation of human intelligence in machines that can learn, reason, and solve problems.",
    "what is machine learning": "Machine Learning is a branch of AI that enables computers to learn from data without being explicitly programmed.",
    "what is deep learning": "Deep Learning is a subset of Machine Learning that uses neural networks with multiple layers.",
    "what is python": "Python is one of the most popular programming languages used in AI, Machine Learning, Data Science, and Web Development.",
    "what is nlp": "Natural Language Processing (NLP) enables computers to understand, interpret, and generate human language.",
    "what is computer vision": "Computer Vision enables computers to understand images and videos just like humans.",
    "what is tensorflow": "TensorFlow is an open-source Machine Learning framework developed by Google.",
    "what is scikit-learn": "Scikit-learn is a Python library used for Machine Learning algorithms like classification and regression.",
    "what is chatbot": "A chatbot is a software application that interacts with users through text or voice.",
    "what is data science": "Data Science combines statistics, programming, and Machine Learning to analyze data.",
    "what is generative ai": "Generative AI creates new content such as text, images, videos, and code using trained AI models.",
    "who created you": "I am a rule-based AI chatbot created using Python and Flask.",
    "bye": "Goodbye! Keep learning AI. 👋"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    user = request.form["message"].lower()

    answer = "Sorry, I don't know the answer yet. Please ask an AI-related question."

    for key in responses:
        if key in user:
            answer = responses[key]
            break

    return render_template(
        "index.html",
        question=user,
        answer=answer
    )

if __name__ == "__main__":
    app.run(debug=True)