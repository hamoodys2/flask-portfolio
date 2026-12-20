from flask import Flask, render_template
import os

app = Flask(__name__)

app.secret_key = os.getenv('SECRET_KEY')


projects = [
    {"name": "Flask Portfolio", "url": "https://github.com/hamoodys2/flask-portfolio", "description": "A personal portfolio built with Flask."},
    {"name": "Cybersecurity Toolkit", "url": "https://github.com/hamoodys2/cyber-toolkit", "description": "A collection of cybersecurity tools written in Python."},
    {"name": "Network Scanner", "url": "https://github.com/hamoodys2/network-scanner", "description": "A simple network scanner using Python and Scapy."}
]


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/projects')
def projects_page():
    return render_template('projects.html', projects=projects)

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=False)



