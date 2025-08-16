from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Route: Home page with feedback form
@app.route('/')
def home():
    return render_template('index.html')

# Route: Submit feedback
@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name = request.form['name']
    email = request.form['email']
    rating = request.form['rating']
    comments = request.form['comments']
    
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO Feedback (name, email, rating, comments)
        VALUES (?, ?, ?, ?)
    ''', (name, email, rating, comments))
    conn.commit()
    conn.close()
    
    return redirect('/')

# Route: Admin dashboard
@app.route('/admin-dashboard')
def admin_dashboard():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM Feedback')
    feedbacks = c.fetchall()
    
    c.execute('SELECT COUNT(*), AVG(rating) FROM Feedback')
    total, avg_rating = c.fetchone()
    
    conn.close()
    
    return render_template('admin.html', feedbacks=feedbacks, total=total, avg_rating=avg_rating)

if __name__ == "__main__":
    app.run(debug=True)
