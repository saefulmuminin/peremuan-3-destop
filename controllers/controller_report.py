from models.model_absensi import Absensi
from models.model_user import User

class ReportController:
    """Controller untuk Report/Laporan"""
    
    @staticmethod
    def get_laporan_bulanan(bulan, tahun):
        """Get laporan absensi bulanan"""
        report = Absensi.get_report_by_month(bulan, tahun)
        
        return {
            'success': True,
            'bulan': bulan,
            'tahun': tahun,
            'data': report
        }
    
    @staticmethod
    def get_detail_absensi_mahasiswa(user_id, bulan=None, tahun=None):
        """Get detail absensi mahasiswa"""
        user = User.get_by_id(user_id)
        if not user:
            return {
                'success': False,
                'message': 'Mahasiswa tidak ditemukan'
            }
        
        absensi_list = Absensi.get_by_user(user_id, bulan, tahun)
        
        return {
            'success': True,
            'user': {
                'id': user['id'],
                'nama': user['nama'],
                'username': user['username']
            },
            'data': absensi_list
        }
