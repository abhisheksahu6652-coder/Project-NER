import os

from flask import Flask, render_template, request, redirect, session
from db import Database
import api

app = Flask(__name__)

# Needed for login sessions. Set SECRET_KEY in your environment for a fixed key;
# otherwise a random one is created each time the app starts (you just log in again).
app.secret_key = os.environ.get('SECRET_KEY') or os.urandom(24)

dbo = Database()


@app.route('/')
def index():
    return render_template('login.html')


@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/perform_registration', methods=['post'])
def perform_registration():
    name = request.form.get('user_ka_name')
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')

    response = dbo.insert(name, email, password)

    if response:
        return render_template('login.html', message="Registration successful. Kindly proceed to login")
    else:
        return render_template('register.html', message='Email already exists')


@app.route('/perform_login', methods=['post'])
def perform_login():
    email = request.form.get('user_ka_email')
    password = request.form.get('user_ka_password')

    response = dbo.search(email, password)

    if response:
        session['user'] = email
        return redirect('/profile')
    else:
        return render_template('login.html', message='incorrect email/password')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')


@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect('/')
    return render_template('profile.html')


@app.route('/ner')
def ner():
    if 'user' not in session:
        return redirect('/')
    return render_template('ner.html')


@app.route('/perform_ner', methods=['POST'])
def perform_ner():
    if 'user' not in session:
        return redirect('/')

    text = request.form.get('ner_text')

    response = api.ner(text)

    return render_template(
        'ner.html',
        response=response,
        text=text
    )


if __name__ == '__main__':
    # debug mode only when you ask for it: set FLASK_DEBUG=1 on your own computer.
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1')
