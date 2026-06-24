from models.model_user import User

class AuthController:
    """Controller untuk Authentication"""
    
    @staticmethod
    def login(username, password):
        """Authenticate user"""
        user = User.login(username, password)
        if user:
            return {
                'success': True,
                'user': user,
                'message': 'Login berhasil'
            }
        return {
            'success': False,
            'message': 'Username atau password salah'
        }
