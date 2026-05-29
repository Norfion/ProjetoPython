from config import MODO_DEBUG   

def print_debug(mensagem):
    if MODO_DEBUG:
        print(mensagem)