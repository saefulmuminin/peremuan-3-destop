import sqlite3
from database import get_connection

def init_database():
    """Initialize database with tables"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            nama TEXT NOT NULL,
            nim TEXT,
            nib TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Check and add columns if they don't exist (migration for existing db)
    cursor.execute("PRAGMA table_info(users)")
    columns = [col[1] for col in cursor.fetchall()]
    if 'nim' not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN nim TEXT")
        cursor.execute("UPDATE users SET nim = 'NIM' || id WHERE role = 'mahasiswa'")
    if 'nib' not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN nib TEXT")
        cursor.execute("UPDATE users SET nib = 'NIP' || id WHERE role = 'dosen'")
    
    # Create Absensi table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS absensi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            tanggal DATE NOT NULL,
            jam_masuk TIME,
            jam_pulang TIME,
            status TEXT DEFAULT 'hadir',
            keterangan TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            UNIQUE(user_id, tanggal)
        )
    ''')
    
    conn.commit()
    conn.close()

def insert_default_data():
    """Insert default users"""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Check if data already exists
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            cursor.execute('''
                INSERT INTO users (username, password, role, nama, nib)
                VALUES (?, ?, ?, ?, ?)
            ''', ('dosen1', '123456', 'dosen', 'Dr. Saeful', '19850101001'))
            
            cursor.execute('''
                INSERT INTO users (username, password, role, nama, nim)
                VALUES (?, ?, ?, ?, ?)
            ''', ('mahasiswa1', '123456', 'mahasiswa', 'Andi Pratama', '220401001'))
            
            cursor.execute('''
                INSERT INTO users (username, password, role, nama, nim)
                VALUES (?, ?, ?, ?, ?)
            ''', ('mahasiswa2', '123456', 'mahasiswa', 'Siti Nurhaliza', '220401002'))
            
            conn.commit()
    except sqlite3.IntegrityError:
        pass
    finally:
        conn.close()
