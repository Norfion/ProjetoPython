import customtkinter as ctk
import math
from modules.auth import verificar_login, cadastrar_usuario, hash_senha
from config import DELAY_PADRAO, COR_SUCESSO, COR_ERRO, NOME_APLICATIVO

ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue")

class LoginCadastroApp(ctk.CTk):
    def __init__(self, on_login_success):
        super().__init__()
        
        self.on_login_success = on_login_success
        self.usuario_id_logado = None
        
        self.title(NOME_APLICATIVO)
        self.geometry("400x500")
        self.resizable(False, False)
        
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.pack(pady=40, padx=40, fill="both", expand=True)
        
        self.mostrar_tela_login()

    def limpar_frame(self):
        """Remove todos os widgets de dentro do frame principal para alternar telas."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def mostrar_tela_login(self):
        self.limpar_frame()
        self.title(NOME_APLICATIVO)
        
        # Título
        label = ctk.CTkLabel(self.main_frame, text="Entre na sua conta", font=("Helvetica", 24, "bold"))
        label.pack(pady=(30, 20))
        
        self.txt_usuario = ctk.CTkEntry(self.main_frame, placeholder_text="Usuário", width=250)
        self.txt_usuario.pack(pady=10)
        
        self.txt_senha = ctk.CTkEntry(self.main_frame, placeholder_text="Senha", show="*", width=250)
        self.txt_senha.pack(pady=10)
        
        self.lbl_feedback = ctk.CTkLabel(self.main_frame, text="", font=("Helvetica", 12, "bold"))
        self.lbl_feedback.pack(pady=5)
        
        btn_login = ctk.CTkButton(self.main_frame, text="Entrar", command=self.executar_login, width=250)
        btn_login.pack(pady=10)
        
        self.txt_senha.bind("<Tab>", lambda event: (btn_login.focus_set(), "break"))
        btn_login.bind("<FocusIn>", lambda event: btn_login.configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["hover_color"]))
        btn_login.bind("<FocusOut>", lambda event: btn_login.configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"]))
        btn_login.bind("<Return>", lambda event: self.executar_login())
        self.txt_senha.bind("<Return>", lambda event: self.executar_login())

        btn_ir_cadastro = ctk.CTkButton(self.main_frame, text="Não tem conta? Cadastre-se", 
                                        fg_color="transparent", hover_color=None, 
                                        command=self.mostrar_tela_cadastro)
        btn_ir_cadastro.pack(pady=10)

    def mostrar_tela_cadastro(self):
        self.limpar_frame()
        self.title(NOME_APLICATIVO)
        
        label = ctk.CTkLabel(self.main_frame, text="Criar nova conta", font=("Helvetica", 24, "bold"))
        label.pack(pady=(30, 15))
        
        self.txt_new_usuario = ctk.CTkEntry(self.main_frame, placeholder_text="Escolha um usuário...", width=250)
        self.txt_new_usuario.pack(pady=8)
        
        self.txt_new_senha = ctk.CTkEntry(self.main_frame, placeholder_text="Escolha uma senha...", show="*", width=250)
        self.txt_new_senha.pack(pady=8)

        self.txt_new_senha_confirm = ctk.CTkEntry(self.main_frame, placeholder_text="Confirme a senha...", show="*", width=250)
        self.txt_new_senha_confirm.pack(pady=8)
        
        self.lbl_feedback_cadastro = ctk.CTkLabel(self.main_frame, text="", font=("Helvetica", 12, "bold"))
        self.lbl_feedback_cadastro.pack(pady=5)
        btn_confirmar = ctk.CTkButton(self.main_frame, text="Registrar", fg_color=COR_SUCESSO, 
                                      hover_color="#059669", command=self.executar_cadastro, width=250)
        btn_confirmar.pack(pady=10)
        
        btn_voltar = ctk.CTkButton(self.main_frame, text="Voltar para o Login", 
                                   fg_color="transparent", command=self.mostrar_tela_login)
        btn_voltar.pack(pady=10)

    def executar_login(self):
        usuario = self.txt_usuario.get()
        senha = self.txt_senha.get()
        
        if not usuario or not senha:
            self.lbl_feedback.configure(text="Preencha todos os campos.", text_color=COR_ERRO)
            return

        senha_criptografada = hash_senha(senha)
        user_id = verificar_login(usuario, senha_criptografada)
        
        if user_id:
            self.usuario_id_logado = user_id
            self.lbl_feedback.configure(text="Login realizado com sucesso!", text_color=COR_SUCESSO)
            self.update()
            
            self.after(DELAY_PADRAO, self.encerrar_login_com_sucesso, user_id)
        else:
            self.lbl_feedback.configure(text="Usuário ou senha incorretos.", text_color=COR_ERRO)

    def encerrar_login_com_sucesso(self, user_id):
        usuario_logado = self.txt_usuario.get()
        
        self.destroy()
        
        if self.on_login_success:
            self.on_login_success(user_id, usuario_logado)

    def executar_cadastro(self):
        usuario = self.txt_new_usuario.get()
        senha = self.txt_new_senha.get()
        senha_confirm = self.txt_new_senha_confirm.get()
        
        if not usuario or not senha or not senha_confirm:
            self.lbl_feedback_cadastro.configure(text="Preencha todos os campos.", text_color=COR_ERRO)
            return
            
        if senha != senha_confirm:
            self.lbl_feedback_cadastro.configure(text="As senhas não coincidem.", text_color=COR_ERRO)
            return
        
        senha_criptografada = hash_senha(senha)
        sucesso, mensagem = cadastrar_usuario(usuario, senha_criptografada)
        
        if sucesso:
            self.lbl_feedback_cadastro.configure(text=mensagem, text_color=COR_SUCESSO)
            
            self.txt_new_usuario.configure(state="disabled")
            self.txt_new_senha.configure(state="disabled")
            self.txt_new_senha_confirm.configure(state="disabled")
            
            self.after(DELAY_PADRAO, self.mostrar_tela_login)
        else:
            self.lbl_feedback_cadastro.configure(text=mensagem, text_color=COR_ERRO)