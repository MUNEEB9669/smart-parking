from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime, timezone
import math

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('parking.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    conn = get_db()
    slots = conn.execute('SELECT * FROM parking_slots').fetchall()
    sessions = conn.execute('''
        SELECT s.*, p.slot_code, p.hourly_rate 
        FROM parking_sessions s 
        JOIN parking_slots p ON s.slot_id = p.slot_id 
        WHERE s.status = "active"
    ''').fetchall()
    conn.close()
    return render_template('index.html', slots=slots, sessions=sessions)

@app.route('/park', methods=['POST'])
def park_vehicle():
    plate = request.form['license_plate'].strip().upper()
    slot_id = request.form['slot_id']
    
    conn = get_db()
    conn.execute('INSERT INTO parking_sessions (license_plate, slot_id) VALUES (?, ?)', (plate, slot_id))
    conn.execute('UPDATE parking_slots SET status = "occupied" WHERE slot_id = ?', (slot_id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/exit/<int:session_id>')
def exit_vehicle(session_id):
    conn = get_db()
    session = conn.execute('''
        SELECT s.*, p.hourly_rate FROM parking_sessions s
        JOIN parking_slots p ON s.slot_id = p.slot_id
        WHERE s.session_id = ?
    ''', (session_id,)).fetchone()
    
    entry_time = datetime.strptime(session['entry_time'], '%Y-%m-%d %H:%M:%S').replace(tzinfo=timezone.utc)
    exit_time = datetime.now(timezone.utc)
    hours = max(1, math.ceil((exit_time - entry_time).total_seconds() / 3600))
    fee = hours * session['hourly_rate']
    
    conn.execute('UPDATE parking_sessions SET exit_time = ?, total_fee = ?, status = "completed" WHERE session_id = ?',
                 (exit_time.strftime('%Y-%m-%d %H:%M:%S'), fee, session_id))
    conn.execute('UPDATE parking_slots SET status = "available" WHERE slot_id = ?', (session['slot_id'],))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
