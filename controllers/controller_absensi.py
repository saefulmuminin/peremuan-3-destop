from models.model_absensi import Absensi
from models.model_user import User
from datetime import datetime, date

class AbsensiController:
    """Controller untuk Absensi"""
    
    @staticmethod
    def absen_masuk(user_id, tanggal=None, status='hadir', keterangan=''):
        """Absen masuk"""
        if tanggal is None:
            tanggal = str(date.today())
        
        jam_masuk = datetime.now().strftime('%H:%M:%S')
        
        # Cek apakah sudah absen hari ini
        existing = Absensi.get_by_user_and_date(user_id, tanggal)
        if existing:
            return {
                'success': False,
                'message': 'Anda sudah absen hari ini'
            }
        
        # Create absensi masuk
        absensi_id = Absensi.create(
            user_id=user_id,
            tanggal=tanggal,
            jam_masuk=jam_masuk,
            status=status.lower(),
            keterangan=keterangan
        )
        
        if absensi_id:
            return {
                'success': True,
                'message': f'Absen masuk berhasil. Jam: {jam_masuk}',
                'data': {
                    'id': absensi_id,
                    'jam_masuk': jam_masuk
                }
            }
        return {
            'success': False,
            'message': 'Gagal absen masuk'
        }
    
    @staticmethod
    def absen_pulang(user_id, tanggal=None):
        """Absen pulang"""
        if tanggal is None:
            tanggal = str(date.today())
        
        jam_pulang = datetime.now().strftime('%H:%M:%S')
        
        # Cek apakah sudah absen masuk
        existing = Absensi.get_by_user_and_date(user_id, tanggal)
        if not existing:
            return {
                'success': False,
                'message': 'Anda belum absen masuk'
            }
        
        # Update jam pulang
        Absensi.update_jam_pulang(user_id, tanggal, jam_pulang)
        
        return {
            'success': True,
            'message': f'Absen pulang berhasil. Jam: {jam_pulang}',
            'data': {
                'jam_pulang': jam_pulang
            }
        }
    
    @staticmethod
    def get_absensi_mahasiswa(user_id, bulan=None, tahun=None):
        """Get absensi mahasiswa"""
        absensi_list = Absensi.get_by_user(user_id, bulan, tahun)
        return {
            'success': True,
            'data': absensi_list
        }
    
    @staticmethod
    def get_all_absensi_hari_ini(tanggal=None):
        """Get semua absensi hari ini"""
        if tanggal is None:
            tanggal = str(date.today())
        
        absensi_list = Absensi.get_all_by_date(tanggal)
        mahasiswa = User.get_all_mahasiswa()
        
        # Buat mapping untuk absensi
        absensi_map = {str(a['user_id']): a for a in absensi_list}
        
        # List semua mahasiswa dan status absensi
        result = []
        for m in mahasiswa:
            status_absensi = absensi_map.get(str(m['id']))
            result.append({
                'user_id': m['id'],
                'nama': m['nama'],
                'username': m['username'],
                'nim': m['nim'],
                'status': status_absensi['status'] if status_absensi else 'belum absen',
                'jam_masuk': status_absensi['jam_masuk'] if status_absensi else '-',
                'jam_pulang': status_absensi['jam_pulang'] if status_absensi else '-',
                'keterangan': status_absensi['keterangan'] if status_absensi else '-'
            })
        
        return {
            'success': True,
            'tanggal': tanggal,
            'data': result
        }
