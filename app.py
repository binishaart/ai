from flask import Flask, render_template, request
import random

# Optional: If using OpenAI API
# import openai
# openai.api_key = "YOUR_OPENAI_API_KEY"

app = Flask(__name__)

def generate_headlines(topic):
    # Mock AI generator (you can replace with GPT API call)
    templates = [
        f"10 Surprising Facts About {topic} You Didn't Know!",
        f"How {topic} Can Change Your Life Today",
        f"The Ultimate Guide to {topic} in 2026",
        f"{topic} Tips That Experts Swear By",
        f"Why Everyone Is Talking About {topic} Right Now",
        f"{topic} Hacks That Will Blow Your Mind",
        f"The Secret of {topic} Revealed!",
        f"{topic} Mistakes You Must Avoid",
        f"How to Master {topic} in Just 7 Days",
        f"Everything You Need to Know About {topic}"
    ]
    random.shuffle(templates)
    return templates[:10]

@app.route("/", methods=["GET", "POST"])
def index():
    headlines = []
    topic = ""
    if request.method == "POST":
        topic = request.form.get("topic")
        if topic:
            headlines = generate_headlines(topic)
    return render_template("index.html", headlines=headlines, topic=topic)

if __name__ == "__main__":
    app.run(debug=True)
