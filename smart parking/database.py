import sqlite3

conn = sqlite3.connect('parking.db')
cursor = conn.cursor()

with open('schema.sql', 'r', encoding='utf-8') as f:
    cursor.executescript(f.read())

slots = [
    ('B-01', 'Bike', 'available', 50.0),
    ('B-02', 'Bike', 'available', 50.0),
    ('C-01', 'Car', 'available', 100.0),
    ('C-02', 'Car', 'available', 100.0)
]

cursor.executemany(
    'INSERT OR IGNORE INTO parking_slots (slot_code, vehicle_type, status, hourly_rate) VALUES (?, ?, ?, ?)',
    slots
)

conn.commit()
conn.close()
print("Database successfully ban gaya!")
