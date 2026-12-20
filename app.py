from flask import Flask, render_template, request, flash
from flask_mail import Mail, Message
import os

app = Flask(__name__)

app.secret_key = os.getenv('SECRET_KEY')

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

mail = Mail(app)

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

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        msg = Message(subject=f"New Contact Form Submission from {name}",
                      sender=app.config['MAIL_USERNAME'],
                      reply_to=email,
                      recipients=['hamoodys2@gmail.com'],
                      body=f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}")

        try:
            mail.send(msg)
            flash("Message sent successfully!", "success")
        except Exception as e:
            flash("Error sending message. Please try again later.", "danger")
            print(e)

    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=False)



