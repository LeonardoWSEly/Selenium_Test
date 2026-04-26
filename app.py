import sqlite3
import os
from flask import Flask, render_template, request

app = Flask(__name__, template_folder='templates')

def setup_banco():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY, 
            username TEXT, 
            password TEXT
        )
    ''')
    
    cursor.execute("DELETE FROM users") 
    cursor.execute("INSERT INTO users VALUES (1, 'admin', 'admin')")
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    user_input = request.form.get('username')
    pass_input = request.form.get('password')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{user_input}' AND password = '{pass_input}'"
    print(f"Executando SQL: {query}")

    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()

    if result:
        return f"<h1>Bem-vindo {result[1]}</h1>"
    else:
        return "<h1>Usuário ou senha inválidos</h1>", 401

if __name__ == '__main__':
    setup_banco()
    app.run(debug=True, port=5000)
    