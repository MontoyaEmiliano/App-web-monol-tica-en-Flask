class AuthService:
    USUARIO = "admin"
    CONTRASENA = "1234"
    
    @staticmethod
    def validar_credenciales(usuario, password):
        """Valida las credenciales del usuario"""
        return usuario == AuthService.USUARIO and password == AuthService.CONTRASENA
    
    @staticmethod
    def esta_autenticado(session):
        """Verifica si el usuario está autenticado"""
        return "user" in session