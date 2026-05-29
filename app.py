from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('home.html')


# Register Page
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            password TEXT
        )
        """)

        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')


# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            return redirect('/dashboard')
        else:
            return "Invalid Email or Password"

    return render_template('login.html')


# Dashboard
@app.route('/dashboard')
def dashboard():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        date TEXT,
        location TEXT
    )
    """)

    cursor.execute("SELECT * FROM events")
    events = cursor.fetchall()

    conn.close()

    return render_template('dashboard.html', events=events)


# Admin Page
@app.route('/admin', methods=['GET', 'POST'])
def admin():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        date TEXT,
        location TEXT
    )
    """)

    if request.method == 'POST':

        title = request.form['title']
        description = request.form['description']
        date = request.form['date']
        location = request.form['location']

        cursor.execute(
            """
            INSERT INTO events(title, description, date, location)
            VALUES (?, ?, ?, ?)
            """,
            (title, description, date, location)
        )

        conn.commit()
        conn.close()

        return "Event Created Successfully"

    conn.close()

    return render_template('admin.html')


# View Events
@app.route('/events')
def events():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM events")
    data = cursor.fetchall()

    conn.close()

    return str(data)


# Create Registration Table
@app.route('/create-registration-table')
def create_registration_table():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registrations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_id INTEGER
    )
    """)

    conn.commit()
    conn.close()

    return "Registration Table Created"


# Register Event
@app.route('/register-event/<int:event_id>')
def register_event(event_id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registrations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_id INTEGER
    )
    """)

    cursor.execute(
        "INSERT INTO registrations(event_id) VALUES(?)",
        (event_id,)
    )

    conn.commit()
    conn.close()

    return "Event Registered Successfully"


# My Events
@app.route('/my-events')
def my_events():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT events.title
    FROM registrations
    JOIN events
    ON registrations.event_id = events.id
    """)

    events = cursor.fetchall()

    conn.close()

    return render_template(
        'my_events.html',
        events=events
    )

if __name__ == '__main__':
    app.run(debug=True)