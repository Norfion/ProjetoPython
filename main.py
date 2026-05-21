from database.connection import inicializar_banco, resetar_banco
from views.login_ui import LoginCadastroApp
from views.menu_ui import MenuPrincipalApp
from config import RESETAR_BANCO_AO_INICIAR

def realizar_login(usuario_id, usuario):
    app_menu = MenuPrincipalApp(usuario_id=usuario_id, usuario=usuario)
    app_menu.mainloop()

def main():
    if RESETAR_BANCO_AO_INICIAR:
        resetar_banco()

    inicializar_banco()
    
    app_login = LoginCadastroApp(on_login_success=realizar_login)
    app_login.mainloop()

if __name__ == "__main__":
    main()