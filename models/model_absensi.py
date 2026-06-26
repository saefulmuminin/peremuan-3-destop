import sqlite3
from database import get_connection
from datetime import datetime, date

class Absensi:
    """Model untuk Absensi"""
    
    @staticmethod
    def create(user_id, tanggal, jam_masuk=None, status='hadir', keterangan=''):
        """Create absensi baru"""
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO absensi (user_id, tanggal, jam_masuk, status, keterangan)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, tanggal, jam_masuk, status, keterangan))
            conn.commit()
            absensi_id = cursor.lastrowid
            conn.close()
            return absensi_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    @staticmethod
    def get_by_user_and_date(user_id, tanggal):
        """Get absensi by user and date"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM absensi 
            WHERE user_id = ? AND tanggal = ?
        ''', (user_id, tanggal))
        absensi = cursor.fetchone()
        conn.close()
        return dict(absensi) if absensi else None
    
    @staticmethod
    def get_by_user(user_id, bulan=None, tahun=None):
        """Get absensi by user"""
        conn = get_connection()
        cursor = conn.cursor()
        
        if bulan and tahun:
            cursor.execute('''
                SELECT * FROM absensi 
                WHERE user_id = ? AND strftime('%m', tanggal) = ? 
                AND strftime('%Y', tanggal) = ?
                ORDER BY tanggal DESC
            ''', (user_id, str(bulan).zfill(2), str(tahun)))
        else:
            cursor.execute('''
                SELECT * FROM absensi 
                WHERE user_id = ? 
                ORDER BY tanggal DESC
            ''', (user_id,))
        
        absensi_list = cursor.fetchall()
        conn.close()
        return [dict(a) for a in absensi_list]
    
    @staticmethod
    def update_jam_pulang(user_id, tanggal, jam_pulang):
        """Update jam pulang"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE absensi 
            SET jam_pulang = ?
            WHERE user_id = ? AND tanggal = ?
        ''', (jam_pulang, user_id, tanggal))
        conn.commit()
        conn.close()
    
    @staticmethod
    def update_status(absensi_id, status, keterangan=''):
        """Update status absensi"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE absensi 
            SET status = ?, keterangan = ?
            WHERE id = ?
        ''', (status, keterangan, absensi_id))
        conn.commit()
        conn.close()
    
    @staticmethod
    def get_all_by_date(tanggal):
        """Get all absensi by date"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.*, u.nama, u.username 
            FROM absensi a 
            JOIN users u ON a.user_id = u.id
            WHERE a.tanggal = ? AND u.role = 'mahasiswa'
            ORDER BY u.nama
        ''', (tanggal,))
        absensi_list = cursor.fetchall()
        conn.close()
        return [dict(a) for a in absensi_list]
    
    @staticmethod
    def get_report_by_month(bulan, tahun):
        """Get laporan absensi by month"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT u.id, u.nama, u.username, u.nim,
                   SUM(CASE WHEN a.status = 'hadir' THEN 1 ELSE 0 END) as hadir,
                   SUM(CASE WHEN a.status = 'izin' THEN 1 ELSE 0 END) as izin,
                   SUM(CASE WHEN a.status = 'sakit' THEN 1 ELSE 0 END) as sakit,
                   SUM(CASE WHEN a.status = 'alpha' THEN 1 ELSE 0 END) as alpha
            FROM users u
            LEFT JOIN absensi a ON u.id = a.user_id 
            AND strftime('%m', a.tanggal) = ? 
            AND strftime('%Y', a.tanggal) = ?
            WHERE u.role = 'mahasiswa'
            GROUP BY u.id
            ORDER BY u.nama
        ''', (str(bulan).zfill(2), str(tahun)))
        reports = cursor.fetchall()
        conn.close()
        return [dict(r) for r in reports]
