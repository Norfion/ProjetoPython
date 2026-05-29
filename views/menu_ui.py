import customtkinter as ctk
import os
from tkinter import messagebox
from modules.books import *
from util.files import *
from config import NOME_APLICATIVO, COR_SUCESSO, COR_ERRO, AUTORES

class MenuPrincipalApp(ctk.CTk):
    def __init__(self, id_usuario, usuario):
        super().__init__()
        
        self.id_usuario = id_usuario
        self.usuario = usuario

        self.title(NOME_APLICATIVO)
        self.geometry("1000x600")
        self.resizable(False, False)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)
        
        self.lbl_logo = ctk.CTkLabel(
            self.sidebar_frame, 
            text=f"📚 {NOME_APLICATIVO}", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.lbl_logo.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        self.lbl_user = ctk.CTkLabel(
            self.sidebar_frame, 
            text=f"Olá, {self.usuario}!", 
            font=ctk.CTkFont(size=14, slant="italic"),
            text_color=COR_SUCESSO 
        )
        self.lbl_user.grid(row=1, column=0, padx=20, pady=(0, 20))
        
        self.btn_meus_livros = ctk.CTkButton(
            self.sidebar_frame, text="📖 Meus Livros", command=self.acao_meus_livros
        )
        self.btn_meus_livros.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        
        self.sub_menu_dinamico = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        self.sub_menu_dinamico.grid(row=3, column=0, sticky="ew")
        
        self.btn_add_livro = ctk.CTkButton(
            self.sub_menu_dinamico, text="➕ Adicionar Livro", command=self.acao_adicionar_livro, fg_color=COR_SUCESSO, hover_color="#10B981"
        )

        self.btn_exportar_livros = ctk.CTkButton(
            self.sub_menu_dinamico, text="📤 Exportar Livros", command=self.acao_exportar_livros, fg_color=COR_SUCESSO, hover_color="#10B981"
        )

        self.btn_importar_livros = ctk.CTkButton(
            self.sub_menu_dinamico, text="📥 Importar Livros", command=self.acao_importar_livros, fg_color=COR_SUCESSO, hover_color="#10B981"
        )

        self.btn_dashboard = ctk.CTkButton(
            self.sidebar_frame, text="📊 Estatísticas", command=self.acao_dashboard
        )
        self.btn_dashboard.grid(row=5, column=0, padx=20, pady=10, sticky="ew")
        
        self.btn_sobre = ctk.CTkButton(
            self.sidebar_frame, 
            text="ℹ️ Sobre o App", 
            fg_color="transparent", 
            border_width=1, 
            command=self.mostrar_tela_sobre
        )
        self.btn_sobre.grid(row=6, column=0, padx=20, pady=10, sticky="ew")
        
        self.btn_sair = ctk.CTkButton(
            self.sidebar_frame, 
            text="Sair do Sistema", 
            fg_color=COR_ERRO, 
            hover_color="#CC3333", 
            command=self.confirmar_saida
        )
        self.btn_sair.grid(row=7, column=0, padx=20, pady=20, sticky="ew")
        
        self.conteudo_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.conteudo_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
        self.mostrar_boas_vindas()

    def limpar_painel_central(self):
        for widget in self.conteudo_frame.winfo_children():
            widget.destroy()
        
        self.btn_add_livro.pack_forget()
        self.btn_exportar_livros.pack_forget()
        self.btn_importar_livros.pack_forget()

    def mostrar_boas_vindas(self):
        self.limpar_painel_central()
        
        lbl_titulo = ctk.CTkLabel(
            self.conteudo_frame, 
            text=f"Bem-vindo ao {NOME_APLICATIVO}!", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        lbl_titulo.pack(pady=(40, 20))
        
        lbl_subtitulo = ctk.CTkLabel(
            self.conteudo_frame, 
            text="Utilize o menu lateral para navegar pelas suas obras, verificar metas e progresso.",
            font=ctk.CTkFont(size=14)
        )
        lbl_subtitulo.pack(pady=10)

    def mostrar_tela_sobre(self):
        self.limpar_painel_central()
        
        lbl_titulo_sobre = ctk.CTkLabel(
            self.conteudo_frame, 
            text="Sobre o Aplicativo", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        lbl_titulo_sobre.pack(pady=(20, 20))
        
        info_projeto = (
            f"🚀 Projeto: {NOME_APLICATIVO}\n\n"
            "🎯 Objetivo:\n"
            "Sistema desenvolvido para a disciplina de Tópicos Especiais em Informática,\n"
            "focado na persistência de dados com MySQL e interface gráfica Python.\n\n"
            "💻 Desenvolvido por:\n"
            f"• {', '.join(AUTORES)}\n\n"
            "🛠️ Tecnologias Utilizadas:\n"
            "• Python 3 & CustomTkinter (Interface Moderna)\n"
            "• MySQL Server & mysql-connector-python\n"
            "• Hashlib (Segurança e Criptografia SHA-256)"
        )
        
        lbl_info = ctk.CTkLabel(
            self.conteudo_frame, 
            text=info_projeto, 
            font=ctk.CTkFont(size=14), 
            justify="left",
            anchor="w"
        )
        lbl_info.pack(pady=20, padx=40, fill="both")
        
        btn_voltar = ctk.CTkButton(
            self.conteudo_frame, text="⬅️ Voltar", command=self.mostrar_boas_vindas
        )
        btn_voltar.pack(pady=20)

    def acao_meus_livros(self):
        self.limpar_painel_central()
        
        self.btn_add_livro.pack(padx=20, pady=5, fill="x")
        self.btn_exportar_livros.pack(padx=20, pady=5, fill="x")
        self.btn_importar_livros.pack(padx=20, pady=5, fill="x")
        
        master_scroll_frame = ctk.CTkScrollableFrame(self.conteudo_frame, width=560)
        master_scroll_frame.pack(pady=10, padx=10, fill="both", expand=True)

        lbl_titulo = ctk.CTkLabel(master_scroll_frame, text="Minha Biblioteca", font=("Helvetica", 22, "bold"))
        lbl_titulo.pack(pady=(15, 10))
    

        sucesso, livros, mensagem = listar_livros_usuario(self.id_usuario)
        
        if sucesso and livros == []:
            lbl_vazio = ctk.CTkLabel(
                master_scroll_frame, 
                text="Nenhum livro registrado ainda.", 
                font=("Helvetica", 14, "italic")
            )
            lbl_vazio.pack(fill="x", pady=(50, 10))
            
            btn_Ir_cadastrar = ctk.CTkButton(
                master_scroll_frame, 
                text="Cadastrar meu primeiro livro", 
                command=self.acao_adicionar_livro
            )
            btn_Ir_cadastrar.pack(pady=10)
            return
        
        for livro in livros:
            if livro['origem'] == 'usuario':
                card = ctk.CTkFrame(master_scroll_frame, fg_color=("#EAEAEA", "#2B2B2B"), corner_radius=10)
                card.pack(pady=8, padx=5, fill="x")
                
                info_frame = ctk.CTkFrame(card, fg_color="transparent")
                info_frame.pack(side="left", padx=15, pady=10, fill="x", expand=True)
                
                lbl_livro_titulo = ctk.CTkLabel(info_frame, text=livro['titulo'], font=("Helvetica", 16, "bold"), anchor="w")
                lbl_livro_titulo.pack(fill="x")
                
                lbl_detalhes = ctk.CTkLabel(
                    info_frame, 
                    text=f"Autor: {livro['autor']}  |  Gênero: {livro['genero']}", 
                    font=("Helvetica", 12), text_color="gray", anchor="w"
                )
                lbl_detalhes.pack(fill="x", pady=(2, 4))
                
                if livro['total_paginas'] is not None and livro['total_paginas'] > 0:
                    paginas_lidas = livro['paginas_lidas'] if livro['paginas_lidas'] is not None else 0
                    total_paginas = livro['total_paginas'] if livro['total_paginas'] is not None else 0

                    if total_paginas > 0:
                        porcentagem = (paginas_lidas / total_paginas) * 100
                    else:
                        porcentagem = 0

                    txt_progresso = f"Progresso: {paginas_lidas}/{total_paginas} pág. ({porcentagem:.1f}%)"
                    
                    if livro['nota'] is not None:
                        txt_progresso += f"  |  Nota: {'★' * livro['nota']}"
                else:
                    txt_progresso = "Progresso: Não iniciado"
                    
                lbl_progresso_status = ctk.CTkLabel(info_frame, text=txt_progresso, font=("Helvetica", 11, "italic"), text_color="#10B981", anchor="w")
                lbl_progresso_status.pack(fill="x")
                
                acoes_frame = ctk.CTkFrame(card, fg_color="transparent")
                acoes_frame.pack(side="right", padx=15, pady=10)
                
                btn_progresso = ctk.CTkButton(
                    acoes_frame, text="Progresso", width=80, height=28,
                    command=lambda l=livro: self.abrir_tela_progresso(l)
                )
                btn_progresso.pack(side="left", padx=5)
                
                btn_excluir = ctk.CTkButton(
                    acoes_frame, text="Excluir", fg_color="#FF4D4D", hover_color="#CC3333", width=70, height=28,
                    command=lambda id_livro=livro['id_livro']: self.executar_exclusao_livro(id_livro)
                )
                btn_excluir.pack(side="left", padx=5)
        
        if any(livro['origem'] == 'Importacao' for livro in livros):
            lbl_titulo_comp = ctk.CTkLabel(master_scroll_frame, text="Biblioteca compartilhada", font=("Helvetica", 22, "bold"))
            lbl_titulo_comp.pack(pady=(25, 10))
            
            for livro in livros:
                if livro['origem'] == 'Importacao':
                    card = ctk.CTkFrame(master_scroll_frame, fg_color=("#EAEAEA", "#2B2B2B"), corner_radius=10)
                    card.pack(pady=8, padx=5, fill="x")
                    
                    info_frame = ctk.CTkFrame(card, fg_color="transparent")
                    info_frame.pack(side="left", padx=15, pady=10, fill="x", expand=True)
                    
                    lbl_livro_titulo = ctk.CTkLabel(info_frame, text=livro['titulo'], font=("Helvetica", 16, "bold"), anchor="w")
                    lbl_livro_titulo.pack(fill="x")
                    
                    lbl_detalhes = ctk.CTkLabel(
                        info_frame, 
                        text=f"Autor: {livro['autor']}  |  Gênero: {livro['genero']}", 
                        font=("Helvetica", 12), text_color="gray", anchor="w"
                    )
                    lbl_detalhes.pack(fill="x", pady=(2, 4))
                    
                    txt_progresso = "Usuário: "
                    if livro['usuario'] is not None:
                        txt_progresso += f"{livro['usuario']}"
                    else:
                        txt_progresso += "Desconhecido"
                        
                    lbl_progresso_status = ctk.CTkLabel(info_frame, text=txt_progresso, font=("Helvetica", 11, "italic"), text_color="#10B981", anchor="w")
                    lbl_progresso_status.pack(fill="x")
                    
                    acoes_frame = ctk.CTkFrame(card, fg_color="transparent")
                    acoes_frame.pack(side="right", padx=15, pady=10)
                    
                    btn_excluir = ctk.CTkButton(
                        acoes_frame, text="Excluir", fg_color="#FF4D4D", hover_color="#CC3333", width=70, height=28,
                        command=lambda id_livro=livro['id_livro']: self.executar_exclusao_livro(id_livro)
                    )
                    btn_excluir.pack(side="left", padx=5)

    def acao_dashboard(self):
        self.limpar_painel_central()

        lbl_titulo = ctk.CTkLabel(self.conteudo_frame, text="📊 Meu Dashboard de Leitura", font=("Helvetica", 24, "bold"))
        lbl_titulo.pack(pady=(20, 5))
        
        lbl_subtitulo = ctk.CTkLabel(self.conteudo_frame, text="Acompanhe o seu desempenho e metas literárias", font=("Helvetica", 14), text_color="gray")
        lbl_subtitulo.pack(pady=(0, 20))

        scroll_frame = ctk.CTkScrollableFrame(self.conteudo_frame, width=560, height=400, fg_color="transparent")
        scroll_frame.pack(pady=10, padx=10, fill="both", expand=True)

        try:
            sucesso, livros, mensagem = listar_livros_usuario(self.id_usuario)

            if not sucesso:
                lbl_erro = ctk.CTkLabel(
                    scroll_frame, 
                    text=f"Não foi possível carregar os dados.\nDetalhe do erro: {mensagem}", 
                    text_color="#ef4444", 
                    font=("Helvetica", 13, "bold")
                )
                lbl_erro.pack(pady=60)
                return

            if not livros:
                lbl_vazio = ctk.CTkLabel(
                    scroll_frame, 
                    text="Nenhum dado encontrado.\nCadastre livros na sua biblioteca para ativar o painel!", 
                    font=("Helvetica", 14, "italic"),
                    text_color="gray"
                )
                lbl_vazio.pack(pady=80)
                return

            total_livros = len(livros)
            total_paginas = 0
            paginas_lidas = 0
            livros_concluidos = 0
            soma_notas = 0
            qtd_notas = 0
            percentual_livros_concluidos = 0.0

            for livro in livros:
                if livro['origem'] == 'usuario':
                    t_pag = int(livro['total_paginas'] or 0)
                    p_lid = int(livro['paginas_lidas'] or 0)
                    nota = livro['nota']

                    # Incrementa contadores globais
                    total_paginas += t_pag
                    paginas_lidas += p_lid

                    # Verifica se o livro está finalizado
                    if (p_lid >= t_pag):
                        livros_concluidos += 1

                    # Filtra e calcula avaliações válidas
                    if nota is not None:
                        soma_notas += float(nota)
                        qtd_notas += 1

            progresso_geral = (paginas_lidas / total_paginas) if total_paginas > 0 else 0
            porcentagem_geral = progresso_geral * 100
            media_notas = (soma_notas / qtd_notas) if qtd_notas > 0 else 0.0
            percentual_livros_concluidos  = (livros_concluidos / total_livros) * 100 if total_livros > 0 else 0.0
            
        except Exception as e:
            lbl_erro = ctk.CTkLabel(
                scroll_frame, 
                text=f"Erro ao processar os dados para o dashboard.\nDetalhe do erro: {e}", 
                text_color="#ef4444", 
                font=("Helvetica", 13, "bold")
            )
            lbl_erro.pack(pady=60)
        
        # 1. Bloco de Progresso Geral (Barra Maciça)
        card_progresso = ctk.CTkFrame(scroll_frame, fg_color=("#EAEAEA", "#2B2B2B"), corner_radius=10)
        card_progresso.pack(fill="x", pady=10, padx=5)
        
        lbl_prog_titulo = ctk.CTkLabel(card_progresso, text="Seu Progresso Global de Leitura", font=("Helvetica", 15, "bold"))
        lbl_prog_titulo.pack(pady=(15, 5))
        
        # Define a cor verde padrão estável (#22c55e) para a barra
        barra_progresso = ctk.CTkProgressBar(card_progresso, width=420, height=14, progress_color="#22c55e")
        barra_progresso.pack(pady=10)
        barra_progresso.set(progresso_geral)
        
        lbl_prog_status = ctk.CTkLabel(card_progresso, text=f"{paginas_lidas} de {total_paginas} páginas devoradas ({porcentagem_geral:.1f}%)", font=("Helvetica", 12))
        lbl_prog_status.pack(pady=(0, 15))

        # Matriz (Grid) para disposição dos mini cards lado a lado
        cards_grid = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        cards_grid.pack(fill="x", pady=10)
        cards_grid.grid_columnconfigure((0, 1, 2), weight=1)

        # Card Indicador 2: Volume de Acervo
        card_obras = ctk.CTkFrame(cards_grid, fg_color=("#EAEAEA", "#2B2B2B"), corner_radius=10)
        card_obras.grid(row=0, column=0, padx=5, sticky="nsew")
        ctk.CTkLabel(card_obras, text="📚 Seu Acervo", font=("Helvetica", 13, "bold")).pack(pady=(12, 0))
        ctk.CTkLabel(card_obras, text=f"{total_livros}", font=("Helvetica", 26, "bold"), text_color="#3b82f6").pack(pady=(5, 12))

        # Card Indicador 3: Metas Cumpridas
        card_concluidos = ctk.CTkFrame(cards_grid, fg_color=("#EAEAEA", "#2B2B2B"), corner_radius=10)
        card_concluidos.grid(row=0, column=1, padx=5, sticky="nsew")

        ctk.CTkLabel(card_concluidos, text="🏆 Concluídos", font=("Helvetica", 13, "bold")).pack(pady=(12, 0))

        valores_frame = ctk.CTkFrame(card_concluidos, fg_color="transparent")
        valores_frame.pack(pady=(5, 12))

        ctk.CTkLabel(
            valores_frame, 
            text=f"{livros_concluidos}", 
            font=("Helvetica", 26, "bold"), 
            text_color="#22c55e"
        ).pack(side="left")

        ctk.CTkLabel(
            valores_frame, 
            text=f" ({percentual_livros_concluidos:.1f}%)", 
            font=("Helvetica", 12, "bold"), 
            text_color="#22c55e"
        ).pack(side="left", anchor="s", pady=(0, 0)) 

        # Card Indicador 4: Critério de Avaliação Médio
        card_notas = ctk.CTkFrame(cards_grid, fg_color=("#EAEAEA", "#2B2B2B"), corner_radius=10)
        card_notas.grid(row=0, column=2, padx=5, sticky="nsew")
        ctk.CTkLabel(card_notas, text="⭐ Nota Média", font=("Helvetica", 13, "bold")).pack(pady=(12, 0))
        ctk.CTkLabel(card_notas, text=f"{media_notas:.1f}", font=("Helvetica", 26, "bold"), text_color="#eab308").pack(pady=(5, 12))

    def confirmar_saida(self):
        resposta = messagebox.askyesno(NOME_APLICATIVO, "Deseja realmente sair do sistema?")
        if resposta:  
            self.quit() 

    def acao_adicionar_livro(self):
        """UI #5: Painel para cadastrar novos livros no sistema."""
        self.limpar_painel_central() 
        
        self.btn_add_livro.pack(padx=20, pady=5, fill="x")
        
        scroll_form = ctk.CTkScrollableFrame(self.conteudo_frame, fg_color="transparent")
        scroll_form.pack(fill="both", expand=True)
        
        lbl_titulo = ctk.CTkLabel(scroll_form, text="Cadastrar Novo Livro", font=("Helvetica", 20, "bold"))
        lbl_titulo.pack(pady=(10, 15)) 
        
        self.txt_titulo_livro = ctk.CTkEntry(scroll_form, placeholder_text="Título do Livro", width=300)
        self.txt_titulo_livro.pack(pady=6) 
        
        self.txt_autor_livro = ctk.CTkEntry(scroll_form, placeholder_text="Autor", width=300)
        self.txt_autor_livro.pack(pady=6) 
        
        self.txt_genero_livro = ctk.CTkEntry(scroll_form, placeholder_text="Gênero Literário", width=300)
        self.txt_genero_livro.pack(pady=6) 
        
        self.txt_total_paginas_cad = ctk.CTkEntry(scroll_form, placeholder_text="Total de Páginas", width=300)
        self.txt_total_paginas_cad.pack(pady=6) 

        self.lbl_feedback_livro = ctk.CTkLabel(scroll_form, text="", font=("Helvetica", 12, "bold"))
        self.lbl_feedback_livro.pack(pady=5) 
        
        self.btn_salvar_livro = ctk.CTkButton(
            scroll_form, 
            text="Salvar Livro", 
            fg_color=COR_SUCESSO, 
            hover_color="#10B981", 
            command=self.executar_cadastro_livro,
            width=200
        )
        self.btn_salvar_livro.pack(pady=15) 
    
    def acao_exportar_livros(self):
        sucesso, livros, mensagem = listar_livros_usuario(self.id_usuario)

        if not sucesso:
            messagebox.showerror(NOME_APLICATIVO, mensagem)
            return

        sucesso, conteudo_json, mensagem = converter_livros_para_json(livros)
        if not sucesso:
            messagebox.showerror(NOME_APLICATIVO, mensagem)
            return

        sucesso, mensagem = salvar_json_em_zip(conteudo_json, self.usuario)
        if sucesso:
            messagebox.showinfo(NOME_APLICATIVO, mensagem)
    

    def acao_importar_livros(self):
        janela_importar = ctk.CTkToplevel(self)
        janela_importar.title(NOME_APLICATIVO)
        janela_importar.geometry("420x260")
        
        janela_importar.lift()
        janela_importar.attributes("-topmost", True)
        janela_importar.resizable(False, False)

        lbl_web = ctk.CTkLabel(
            janela_importar, 
            text="Endereço Web (URL) do JSON", 
            font=("Arial", 12, "bold")
        )
        lbl_web.pack(pady=(20, 5))

        txt_url = ctk.CTkEntry(
            janela_importar, 
            placeholder_text="https://exemplo.com/livros.json", 
            width=360
        )
        txt_url.pack(pady=5)

        btn_importar_web = ctk.CTkButton(
            janela_importar, 
            text="Importar JSON", 
            command=lambda: executar_importacao("web")
        )
        btn_importar_web.pack(pady=5)

        lbl_divisor = ctk.CTkLabel(janela_importar, text="— OU —", font=("Arial", 10, "italic"))
        lbl_divisor.pack(pady=10)

        btn_importar_local = ctk.CTkButton(
            janela_importar, 
            text="📂 Procurar Arquivo JSON Local", 
            fg_color="#2c3e50", 
            hover_color="#34495e", 
            command=lambda: executar_importacao("local")
        )
        btn_importar_local.pack(pady=5)

        def executar_importacao(tipo):
            nome_arquivo = None

            if tipo == "web":
                url = txt_url.get().strip()
                
                sucesso, dados, mensagem = pegar_JSON_via_web(url)

                nome_arquivo = "importacao_web"
            elif tipo == "local":
                sucesso, dados, mensagem = pegar_JSON_via_diretorio(None)

            if sucesso:
                if tipo == "local":
                    nome_arquivo = mensagem[mensagem.find("[") + 1 : mensagem.find("]")] or "importacao_local"
                
                sucesso, mensagem = importar_livros(self.id_usuario, nome_arquivo, dados)
                
                if sucesso:
                    messagebox.showinfo(NOME_APLICATIVO, mensagem)
                    janela_importar.destroy() 
                    self.acao_meus_livros()    

            if not sucesso and "cancelada pelo usuário" not in mensagem.lower():
                messagebox.showerror(NOME_APLICATIVO, mensagem)

    def executar_cadastro_livro(self):
        titulo = self.txt_titulo_livro.get()
        autor = self.txt_autor_livro.get()
        genero = self.txt_genero_livro.get()
        total_paginas = self.txt_total_paginas_cad.get()

        sucesso, mensagem = cadastrar_livro(titulo, autor, genero, self.id_usuario, total_paginas)

        if sucesso:
            self.lbl_feedback_livro.configure(text=mensagem, text_color=COR_SUCESSO)
            self.txt_titulo_livro.delete(0, 'end')
            self.txt_autor_livro.delete(0, 'end')
            self.txt_genero_livro.delete(0, 'end')
            self.txt_total_paginas_cad.delete(0, 'end')
        else:
            self.lbl_feedback_livro.configure(text=mensagem, text_color=COR_ERRO)
        
    def abrir_tela_progresso(self, livro):
        self.limpar_painel_central()
        
        self.livro_atual_id = livro['id_livro']
        self.livro_total_paginas_fixo = livro.get('total_paginas', 0)
        
        lbl_titulo = ctk.CTkLabel(
            self.conteudo_frame, 
            text=f"Progresso de Leitura: {livro['titulo']}", 
            font=("Helvetica", 20, "bold")
        )
        lbl_titulo.pack(pady=(10, 15))
        
        lbl_paginas_lidas = ctk.CTkLabel(self.conteudo_frame, text="Páginas Lidas:", font=("Helvetica", 12))
        lbl_paginas_lidas.pack(anchor="w", padx=40)
        self.txt_paginas_lidas = ctk.CTkEntry(self.conteudo_frame, placeholder_text="Ex: 50", width=300)
        self.txt_paginas_lidas.pack(pady=4)
        if livro.get('paginas_lidas') is not None:
            self.txt_paginas_lidas.insert(0, str(livro['paginas_lidas']))
            
        lbl_total_paginas = ctk.CTkLabel(self.conteudo_frame, text="Total de Páginas do Livro (Definido no cadastro):", font=("Helvetica", 12))
        lbl_total_paginas.pack(anchor="w", padx=40)
        self.txt_total_paginas_view = ctk.CTkEntry(self.conteudo_frame, width=300, state="disabled")
        self.txt_total_paginas_view.pack(pady=4)
        
        self.txt_total_paginas_view.configure(state="normal")
        self.txt_total_paginas_view.insert(0, str(self.livro_total_paginas_fixo))
        self.txt_total_paginas_view.configure(state="disabled")

        lbl_nota = ctk.CTkLabel(self.conteudo_frame, text="Sua Nota (1-5):", font=("Helvetica", 12))
        lbl_nota.pack(anchor="w", padx=40)
        self.txt_nota_livro = ctk.CTkEntry(self.conteudo_frame, placeholder_text="Ex: 5", width=300)
        self.txt_nota_livro.pack(pady=4)
        if livro.get('nota') is not None:
            self.txt_nota_livro.insert(0, str(livro['nota']))

        lbl_comentario = ctk.CTkLabel(self.conteudo_frame, text="Comentários:", font=("Helvetica", 12))
        lbl_comentario.pack(anchor="w", padx=40)
        self.txt_comentario_livro = ctk.CTkEntry(self.conteudo_frame, placeholder_text="O que achou do livro?", width=300)
        self.txt_comentario_livro.pack(pady=4)
        if livro.get('comentario') is not None:
            self.txt_comentario_livro.insert(0, str(livro['comentario']))

        self.lbl_feedback_progresso = ctk.CTkLabel(self.conteudo_frame, text="", font=("Helvetica", 12, "bold"))
        self.lbl_feedback_progresso.pack(pady=5)

        self.btn_atualizar_progresso = ctk.CTkButton(
            self.conteudo_frame, 
            text="Atualizar progresso", 
            fg_color=COR_SUCESSO, 
            hover_color="#10B981", 
            command=self.executar_atualizacao_progresso, 
            width=200
        )
        self.btn_atualizar_progresso.pack(pady=15)

    def executar_atualizacao_progresso(self):
        paginas_lidas = self.txt_paginas_lidas.get()
        nota = self.txt_nota_livro.get()
        comentario = self.txt_comentario_livro.get()

        sucesso, mensagem = salvar_ou_atualizar_progresso(self.livro_atual_id, paginas_lidas, nota, comentario)

        if sucesso:
            self.lbl_feedback_progresso.configure(text=mensagem, text_color=COR_SUCESSO)
            self.txt_paginas_lidas.delete(0, 'end')
            self.txt_nota_livro.delete(0, 'end')
            self.txt_comentario_livro.delete(0, 'end')
        else:
            self.lbl_feedback_progresso.configure(text=mensagem, text_color=COR_ERRO)

    def executar_exclusao_livro(self, id_livro):
        resposta = messagebox.askyesno(NOME_APLICATIVO, "Tem certeza que deseja excluir este livro?")
        if resposta:
            sucesso, mensagem = excluir_livro(id_livro)
            if sucesso:
                self.acao_meus_livros()
            else:
                messagebox.showerror(NOME_APLICATIVO, mensagem)