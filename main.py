from database.connection import inicializar_banco, apagar_banco
from views.login_ui import LoginCadastroApp
from views.menu_ui import MenuPrincipalApp
from util.debug import print_debug
from config import RESETAR_BANCO_AO_INICIAR

def realizar_login(id_usuario, usuario):
    app_menu = MenuPrincipalApp(id_usuario=id_usuario, usuario=usuario)
    app_menu.mainloop()

def main():
    if RESETAR_BANCO_AO_INICIAR:
        apagar_banco()

    inicializar_banco()

    if RESETAR_BANCO_AO_INICIAR:
        print_debug("Banco de dados resetado e inicializado com sucesso.")
    
    app_login = LoginCadastroApp(on_login_success=realizar_login)
    app_login.mainloop()

if __name__ == "__main__":
    main()