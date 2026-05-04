from flask import Flask, render_template
import requests

app = Flask(__name__, template_folder='Vorlagen')

BACKEND_URL = "http://localhost:5002/api/posts"

@app.route('/')
def index():
    try:
        response = requests.get(BACKEND_URL)
        posts = response.json()
    except:
        posts = []

    return render_template('index.html', posts=posts)

if __name__ == '__main__':
    app.run(port=5000, debug=True)