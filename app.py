
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    question = ""
    result = None

    if request.method == 'POST':
        question = request.form.get('question')

    return render_template(
        'index.html',
        question=question,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)
