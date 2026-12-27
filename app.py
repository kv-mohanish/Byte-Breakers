"""Local quiz demonstration. No biometric verification or webcam upload."""
from flask import Flask, jsonify, render_template, request

QUESTIONS = {
    "q1": ("Virat Kohli", "David Warner", "AB de Villiers", "Chris Gayle"),
    "q2": ("Australia", "India", "England", "New Zealand"),
    "q3": ("AB de Villiers", "Corey Anderson", "Virat Kohli", "Shahid Afridi"),
    "q4": ("Shane Warne", "Muttiah Muralitharan", "James Anderson", "Anil Kumble"),
    "q5": ("Chris Gayle", "Rohit Sharma", "MS Dhoni", "AB de Villiers"),
}

def create_app():
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/exam")
    def exam():
        return render_template("exam.html")

    @app.post("/submit_exam")
    def submit_exam():
        answers = request.get_json(silent=True)
        if not isinstance(answers, dict) or set(answers) != set(QUESTIONS):
            return jsonify(error="Answer all five questions."), 400
        if any(answer not in QUESTIONS[key] for key, answer in answers.items()):
            return jsonify(error="Choose valid answer options."), 400
        return jsonify(status="success"), 200

    @app.get("/submission_success")
    def submission_success():
        return render_template("submission_success.html")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
