from flask import Flask, render_template, request
from utils import extract_text, get_score, missing_skills

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    score = None
    missing = None

    if request.method == 'POST':
        file = request.files['resume']
        jd = request.form['jd']

        resume_text = extract_text(file)

        resume_text = resume_text.lower()
        jd = jd.lower()

        score = get_score(resume_text, jd)
        missing = missing_skills(resume_text, jd)

    return render_template('index.html', score=score, missing=missing)


print("Flask app is starting...")   # 👈 IMPORTANT DEBUG LINE

app.run(host='0.0.0.0', port=5000)