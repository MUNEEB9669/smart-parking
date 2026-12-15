CREATE TABLE IF NOT EXISTS parking_slots (
    slot_id INTEGER PRIMARY KEY AUTOINCREMENT,
    slot_code TEXT NOT NULL UNIQUE,
    vehicle_type TEXT NOT NULL,
    status TEXT DEFAULT 'available',
    hourly_rate REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS parking_sessions (
    session_id INTEGER PRIMARY KEY AUTOINCREMENT,
    license_plate TEXT NOT NULL,
    slot_id INTEGER NOT NULL,
    entry_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    exit_time TIMESTAMP,
    total_fee REAL DEFAULT 0,
    status TEXT DEFAULT 'active',
    FOREIGN KEY (slot_id) REFERENCES parking_slots(slot_id)
);
