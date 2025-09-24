import customtkinter as ctk
from tkinter import messagebox
import random

# === CONFIGURAÇÃO GLOBAL ===
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Variável global de tema
modo_escuro = False

# === CRIAÇÃO DA JANELA PRINCIPAL ===
app = ctk.CTk()
app.geometry("1200x700")
app.minsize(900, 500)
app.title("Sistema de Gerenciamento")

# Dados de exemplo para promoções
promocoes_mes = [
    {"nome": "Arroz 5kg", "preco_original": 25.90, "preco_promocional": 22.90, "desconto": "12%"},
    {"nome": "Feijão 1kg", "preco_original": 9.50, "preco_promocional": 8.50, "desconto": "11%"},
    {"nome": "Óleo 900ml", "preco_original": 8.80, "preco_promocional": 7.80, "desconto": "11%"},
    {"nome": "Macarrão 500g", "preco_original": 4.90, "preco_promocional": 4.20, "desconto": "14%"},
    {"nome": "Café 250g", "preco_original": 11.90, "preco_promocional": 9.90, "desconto": "17%"},
    {"nome": "Açúcar 1kg", "preco_original": 5.50, "preco_promocional": 4.50, "desconto": "18%"},
    {"nome": "Leite 1L", "preco_original": 4.80, "preco_promocional": 3.99, "desconto": "17%"},
    {"nome": "Sabão em Pó", "preco_original": 15.90, "preco_promocional": 12.90, "desconto": "19%"}
]

# === FUNÇÃO: EXIBIR TELA DE INFORMAÇÕES DO USUÁRIO ===
def mostrar_info_usuario():
    for w in app.winfo_children():
        w.destroy()
    app.title("👤 Informações do Usuário")

    # Cores e fontes
    PRIMARY_COLOR = "#FF7043"
    HOVER_COLOR = "#FF5722"
    BACKGROUND_COLOR = "#F8F8F8"
    CARD_COLOR = "#FFFFFF"
    TEXT_COLOR = "#333333"

    # === FRAME PRINCIPAL ===
    main_frame = ctk.CTkFrame(app, fg_color=BACKGROUND_COLOR)
    main_frame.pack(fill="both", expand=True)

    # === HEADER ===
    header = ctk.CTkFrame(main_frame, fg_color=CARD_COLOR, corner_radius=0)
    header.pack(fill="x")
    header.grid_columnconfigure(0, weight=1)
    header.grid_columnconfigure(1, weight=0)
    header.grid_columnconfigure(2, weight=0)

    ctk.CTkLabel(
        header,
        text="👤 Informações do Usuário",
        text_color=PRIMARY_COLOR,
        font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold")
    ).grid(row=0, column=0, sticky="w", padx=20, pady=15)

    # Botão para voltar ao menu principal
    btn_voltar = ctk.CTkButton(
        header,
        text="⬅️ Voltar",
        width=100, height=36,
        fg_color=PRIMARY_COLOR,
        hover_color=HOVER_COLOR,
        text_color="#FFFFFF",
        corner_radius=8,
        command=mostrar_menu
    )
    btn_voltar.grid(row=0, column=1, sticky="e", padx=(0, 10), pady=15)

    # === INTERRUPTOR MODO ESCURO ===
    switch_tema = ctk.CTkSwitch(
        header,
        text="🌙 Escuro",
        command=alternar_tema
    )
    switch_tema.grid(row=0, column=2, padx=(10, 20), pady=15)

    # === SEPARADOR ===
    ctk.CTkFrame(main_frame, fg_color="#E0E0E0", height=1).pack(fill="x", padx=20)

    # === CONTEÚDO PRINCIPAL ===
    content_frame = ctk.CTkFrame(main_frame, fg_color=BACKGROUND_COLOR)
    content_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Frame de informações do usuário
    info_frame = ctk.CTkFrame(content_frame, fg_color=CARD_COLOR, corner_radius=12)
    info_frame.pack(fill="x", pady=(0, 20))

    ctk.CTkLabel(
        info_frame,
        text="Dados Pessoais",
        text_color=PRIMARY_COLOR,
        font=ctk.CTkFont(size=18, weight="bold")
    ).pack(anchor="w", padx=20, pady=(15, 10))

    user_info = [
        ("👤 Nome:", "Maria Silva Santos"),
        ("📧 E-mail:", "maria.silva@email.com"),
        ("📞 Telefone:", "(11) 98765-4321"),
        ("📍 Endereço:", "Rua das Flores, 123 - São Paulo/SP")
    ]

    for label, value in user_info:
        row = ctk.CTkFrame(info_frame, fg_color="transparent")
        row.pack(fill="x", padx=20, pady=5)
        ctk.CTkLabel(row, text=label, text_color=TEXT_COLOR, font=ctk.CTkFont(size=14, weight="bold")).pack(side="left")
        ctk.CTkLabel(row, text=value, text_color=TEXT_COLOR, font=ctk.CTkFont(size=14)).pack(side="left", padx=(10, 0))

    # Botão para editar informações
    ctk.CTkButton(
        info_frame,
        text="✏️ Editar Informações",
        width=200, height=36,
        fg_color=PRIMARY_COLOR,
        hover_color=HOVER_COLOR,
        text_color="#FFFFFF",
        corner_radius=8,
        font=ctk.CTkFont(size=14),
        command=lambda: messagebox.showinfo("Editar", "Funcionalidade em desenvolvimento.")
    ).pack(pady=15)

    # Frame de promoções
    promocoes_frame = ctk.CTkFrame(content_frame, fg_color=CARD_COLOR, corner_radius=12)
    promocoes_frame.pack(fill="both", expand=True)

    ctk.CTkLabel(
        promocoes_frame,
        text="🔥 Promoções do Mês",
        text_color=PRIMARY_COLOR,
        font=ctk.CTkFont(size=18, weight="bold")
    ).pack(anchor="w", padx=20, pady=(15, 10))

    # Frame rolável para promoções
    promocoes_scroll = ctk.CTkScrollableFrame(promocoes_frame, fg_color="transparent")
    promocoes_scroll.pack(fill="both", expand=True, padx=10, pady=10)

    for promocao in promocoes_mes:
        card = ctk.CTkFrame(promocoes_scroll, fg_color="#FFF5EE", corner_radius=12)
        card.pack(fill="x", pady=8)

        # Informações do produto em promoção
        info_col = ctk.CTkFrame(card, fg_color="transparent")
        info_col.pack(side="left", fill="both", expand=True, padx=15, pady=10)

        ctk.CTkLabel(
            info_col,
            text=promocao["nome"],
            text_color=PRIMARY_COLOR,
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w")

        preco_original = ctk.CTkLabel(
            info_col,
            text=f"De: R$ {promocao['preco_original']:.2f}",
            text_color="#888888",
            font=ctk.CTkFont(size=14)
        )
        preco_original.pack(anchor="w", pady=(5, 0))
        # Adiciona riscado no preço original
        preco_original.configure(text=f"De: R$ {promocao['preco_original']:.2f}")

        ctk.CTkLabel(
            info_col,
            text=f"Por: R$ {promocao['preco_promocional']:.2f}",
            text_color="#E53935",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(anchor="w", pady=(2, 0))

        # Badge de desconto
        discount_badge = ctk.CTkFrame(card, fg_color="#E53935", corner_radius=8)
        discount_badge.pack(side="right", padx=15, pady=10)

        ctk.CTkLabel(
            discount_badge,
            text=f"🔻 {promocao['desconto']} OFF",
            text_color="white",
            font=ctk.CTkFont(size=12, weight="bold")
        ).pack(padx=10, pady=5)

# === FUNÇÃO: EXIBE MENU DE PRODUTOS ===
def mostrar_menu():
    for w in app.winfo_children():
        w.destroy()
    app.title("🛍️ Loja Virtual")

    # Cores e fontes
    PRIMARY_COLOR    = "#FF7043"
    HOVER_COLOR      = "#FF5722"
    BACKGROUND_COLOR = "#F8F8F8"
    CARD_COLOR       = "#FFFFFF"
    TEXT_COLOR       = "#333333"

    # === FRAME PRINCIPAL ===
    main_frame = ctk.CTkFrame(app, fg_color=BACKGROUND_COLOR)
    main_frame.pack(fill="both", expand=True)

    # === HEADER ===
    header = ctk.CTkFrame(main_frame, fg_color=CARD_COLOR, corner_radius=0)
    header.pack(fill="x")
    header.grid_columnconfigure(0, weight=1)
    header.grid_columnconfigure(1, weight=0)
    header.grid_columnconfigure(2, weight=0)
    header.grid_columnconfigure(3, weight=0)
    header.grid_columnconfigure(4, weight=0)

    ctk.CTkLabel(
        header,
        text="🛍️ Loja Virtual",
        text_color=PRIMARY_COLOR,
        font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold")
    ).grid(row=0, column=0, sticky="w", padx=20, pady=15)

    # Botão para informações do usuário
    btn_user = ctk.CTkButton(
        header,
        text="👤",
        width=48, height=36,
        fg_color=PRIMARY_COLOR,
        hover_color=HOVER_COLOR,
        text_color="#FFFFFF",
        corner_radius=8,
        command=mostrar_info_usuario
    )
    btn_user.grid(row=0, column=1, sticky="e", padx=(0,5), pady=15)

    entry_search = ctk.CTkEntry(
        header,
        placeholder_text="Buscar produto…",
        width=180, height=36, corner_radius=8,
        fg_color=BACKGROUND_COLOR,
        text_color=TEXT_COLOR,
        font=ctk.CTkFont(size=14)
    )
    entry_search.grid(row=0, column=2, sticky="e", padx=(0,5), pady=15)

    btn_search = ctk.CTkButton(
        header,
        text="🔍",
        width=48, height=36,
        fg_color=PRIMARY_COLOR,
        hover_color=HOVER_COLOR,
        text_color="#FFFFFF",
        corner_radius=8
    )
    btn_search.grid(row=0, column=3, sticky="e", padx=(5,5), pady=15)

    # === INTERRUPTOR MODO ESCURO ===
    switch_tema = ctk.CTkSwitch(
        header,
        text="🌙 Escuro",
        command=alternar_tema
    )
    switch_tema.grid(row=0, column=4, padx=(10,20), pady=15)

    # Dados iniciais
    produtos = [
        {"nome": "Arroz 5kg", "preco": 22.90},
        {"nome": "Feijão 1kg", "preco": 8.50},
        {"nome": "Óleo 900ml", "preco": 7.80},
        {"nome": "Macarrão 500g", "preco": 4.20},
        {"nome": "Café 250g", "preco": 9.90}
    ]
    carrinho = []

    # === SEPARADOR ===
    ctk.CTkFrame(main_frame, fg_color="#E0E0E0", height=1).pack(fill="x", padx=20)

    # === ABA DE TABS ===
    tabs = ctk.CTkTabview(
        main_frame,
        fg_color=BACKGROUND_COLOR,
        segmented_button_selected_color=PRIMARY_COLOR,
        segmented_button_selected_hover_color=HOVER_COLOR
    )
    tabs.pack(fill="both", expand=True, padx=20, pady=20)
    tabs.add("Produtos")
    tabs.add("Carrinho")
    tabs.add("Promoções")  # Nova aba para promoções

    # === FRAME PRODUTOS ===
    produtos_frame = ctk.CTkScrollableFrame(
        tabs.tab("Produtos"),
        fg_color=BACKGROUND_COLOR,
        corner_radius=0
    )
    produtos_frame.pack(fill="both", expand=True, padx=10, pady=(0,10))

    form = ctk.CTkFrame(tabs.tab("Produtos"), fg_color=CARD_COLOR, corner_radius=12)
    form.pack(fill="x", padx=10, pady=10)

    entry_nome = ctk.CTkEntry(
        form, placeholder_text="Nome do produto",
        width=300, height=36, corner_radius=8,
        fg_color=BACKGROUND_COLOR,
        text_color=TEXT_COLOR,
        font=ctk.CTkFont(size=14)
    )
    entry_nome.pack(side="left", padx=(20,10), pady=12)

    entry_preco = ctk.CTkEntry(
        form, placeholder_text="Preço (ex: 10.99)",
        width=150, height=36, corner_radius=8,
        fg_color=BACKGROUND_COLOR,
        text_color=TEXT_COLOR,
        font=ctk.CTkFont(size=14)
    )
    entry_preco.pack(side="left", padx=(0,10), pady=12)

    def adicionar_produto():
        nome = entry_nome.get().strip()
        preco = entry_preco.get().replace(",", ".").strip()
        if not nome or not preco:
            messagebox.showwarning("Atenção", "Preencha nome e preço válidos.")
            return
        try:
            valor = float(preco)
        except ValueError:
            messagebox.showerror("Erro", "Formato de preço inválido.")
            return
        produtos.append({"nome": nome, "preco": valor})
        entry_nome.delete(0, "end")
        entry_preco.delete(0, "end")
        atualizar_lista_produtos()
        messagebox.showinfo("Sucesso", f"Produto '{nome}' adicionado.")

    btn_add_prod = ctk.CTkButton(
        form,
        text="➕ Adicionar produto",
        width=160, height=36,
        fg_color=PRIMARY_COLOR,
        hover_color=HOVER_COLOR,
        text_color="#FFFFFF",
        corner_radius=10,
        font=ctk.CTkFont(size=14),
        command=adicionar_produto
    )
    btn_add_prod.pack(side="right", padx=(10,20), pady=12)

    # Atualizações
    def atualizar_lista_produtos():
        term = entry_search.get().lower().strip()
        for w in produtos_frame.winfo_children():
            w.destroy()
        for prod in produtos:
            if term and term not in prod["nome"].lower():
                continue
            card = ctk.CTkFrame(produtos_frame, fg_color=CARD_COLOR, corner_radius=12)
            card.pack(fill="x", pady=8, padx=8)
            ctk.CTkLabel(
                card,
                text=f"{prod['nome']}  —  R$ {prod['preco']:.2f}",
                text_color=TEXT_COLOR,
                font=ctk.CTkFont(size=16, weight="bold")
            ).pack(side="left", padx=20, pady=15)
            ctk.CTkButton(
                card,
                text="➕ Adicionar",
                width=120, height=36,
                fg_color=PRIMARY_COLOR,
                hover_color=HOVER_COLOR,
                text_color="#FFFFFF",
                corner_radius=10,
                font=ctk.CTkFont(size=14),
                command=lambda p=prod: adicionar_ao_carrinho(p)
            ).pack(side="right", padx=20)

    carrinho_frame = ctk.CTkScrollableFrame(
        tabs.tab("Carrinho"),
        fg_color=BACKGROUND_COLOR,
        corner_radius=0
    )
    carrinho_frame.pack(fill="both", expand=True, padx=10, pady=(10,0))

    def atualizar_carrinho():
        for w in carrinho_frame.winfo_children():
            w.destroy()
        if not carrinho:
            ctk.CTkLabel(
                carrinho_frame,
                text="Seu carrinho está vazio",
                text_color=TEXT_COLOR,
                font=ctk.CTkFont(size=16)
            ).pack(pady=20)
            return
        total = 0.0
        for prod in carrinho:
            total += prod["preco"]
            card = ctk.CTkFrame(carrinho_frame, fg_color=CARD_COLOR, corner_radius=12)
            card.pack(fill="x", pady=8, padx=8)
            ctk.CTkLabel(
                card,
                text=f"{prod['nome']} — R$ {prod['preco']:.2f}",
                text_color=TEXT_COLOR,
                font=ctk.CTkFont(size=15)
            ).pack(side="left", padx=20, pady=12)
            ctk.CTkButton(
                card,
                text="🗑️ Remover",
                width=120, height=36,
                fg_color="#D32F2F",
                hover_color="#B71C1C",
                text_color="#FFFFFF",
                corner_radius=10,
                font=ctk.CTkFont(size=14),
                command=lambda p=prod: remover_do_carrinho(p)
            ).pack(side="right", padx=20)
        ctk.CTkLabel(
            carrinho_frame,
            text=f"🧾 Total: R$ {total:.2f}",
            text_color=PRIMARY_COLOR,
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=20)

    def adicionar_ao_carrinho(prod):
        carrinho.append(prod)
        atualizar_carrinho()

    def remover_do_carrinho(prod):
        carrinho.remove(prod)
        atualizar_carrinho()

    btn_finalizar = ctk.CTkButton(
        tabs.tab("Carrinho"),
        text="✅ Finalizar compra",
        width=200, height=44,
        fg_color=PRIMARY_COLOR,
        hover_color=HOVER_COLOR,
        text_color="#FFFFFF",
        corner_radius=12,
        font=ctk.CTkFont(size=16, weight="bold"),
        command=lambda: (
            messagebox.showinfo("Compra concluída", f"Total pago: R$ {sum(p['preco'] for p in carrinho):.2f}"),
            carrinho.clear(),
            atualizar_carrinho()
        )
    )
    btn_finalizar.pack(pady=20)

    # === FRAME PROMOÇÕES ===
    promocoes_frame = ctk.CTkScrollableFrame(
        tabs.tab("Promoções"),
        fg_color=BACKGROUND_COLOR,
        corner_radius=0
    )
    promocoes_frame.pack(fill="both", expand=True, padx=10, pady=10)

    # Título das promoções
    ctk.CTkLabel(
        promocoes_frame,
        text="🔥 Promoções do Mês",
        text_color=PRIMARY_COLOR,
        font=ctk.CTkFont(size=20, weight="bold")
    ).pack(pady=(0, 15))

    # Adicionar cards de promoção
    for promocao in promocoes_mes:
        card = ctk.CTkFrame(promocoes_frame, fg_color="#FFF5EE", corner_radius=12)
        card.pack(fill="x", pady=8)

        # Informações do produto em promoção
        info_col = ctk.CTkFrame(card, fg_color="transparent")
        info_col.pack(side="left", fill="both", expand=True, padx=15, pady=10)

        ctk.CTkLabel(
            info_col,
            text=promocao["nome"],
            text_color=PRIMARY_COLOR,
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w")

        preco_original = ctk.CTkLabel(
            info_col,
            text=f"De: R$ {promocao['preco_original']:.2f}",
            text_color="#888888",
            font=ctk.CTkFont(size=14)
        )
        preco_original.pack(anchor="w", pady=(5, 0))

        ctk.CTkLabel(
            info_col,
            text=f"Por: R$ {promocao['preco_promocional']:.2f}",
            text_color="#E53935",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(anchor="w", pady=(2, 0))

        # Badge de desconto
        discount_badge = ctk.CTkFrame(card, fg_color="#E53935", corner_radius=8)
        discount_badge.pack(side="right", padx=15, pady=10)

        ctk.CTkLabel(
            discount_badge,
            text=f"🔻 {promocao['desconto']} OFF",
            text_color="white",
            font=ctk.CTkFont(size=12, weight="bold")
        ).pack(padx=10, pady=5)

        # Botão para adicionar ao carrinho diretamente da promoção
        btn_add = ctk.CTkButton(
            card,
            text="➕ Adicionar",
            width=100, height=30,
            fg_color=PRIMARY_COLOR,
            hover_color=HOVER_COLOR,
            text_color="#FFFFFF",
            corner_radius=8,
            font=ctk.CTkFont(size=12),
            command=lambda p=promocao: adicionar_promocao_ao_carrinho(p)
        )
        btn_add.pack(side="right", padx=(0, 10), pady=10)

    def adicionar_promocao_ao_carrinho(promocao):
        # Adiciona o produto promocional ao carrinho
        carrinho.append({"nome": promocao["nome"], "preco": promocao["preco_promocional"]})
        atualizar_carrinho()
        # Muda para a aba do carrinho
        tabs.set("Carrinho")
        messagebox.showinfo("Sucesso", f"Produto '{promocao['nome']}' adicionado ao carrinho!")

    entry_search.bind("<KeyRelease>", lambda e: atualizar_lista_produtos())
    btn_search.configure(command=atualizar_lista_produtos)
    atualizar_lista_produtos()
    atualizar_carrinho()

# === FUNÇÃO: VALIDAÇÃO DO LOGIN ===
def on_login():
    user = entry_user.get().strip()
    pwd  = entry_pass.get().strip()
    if not user or not pwd:
        messagebox.showwarning("Atenção", "Informe usuário e senha.")
        return
    mostrar_menu()

# === FUNÇÃO: CADASTRO ===
def abrir_cadastro():
    cadastro_win = ctk.CTkToplevel(app)
    cadastro_win.title("Cadastro de Usuário")
    cadastro_win.geometry("400x400")
    ctk.CTkLabel(cadastro_win, text="Cadastro", font=ctk.CTkFont(size=22, weight="bold")).pack(pady=20)
    entry_nome_cad = ctk.CTkEntry(cadastro_win, placeholder_text="Nome completo", width=300, height=40)
    entry_nome_cad.pack(pady=10)
    entry_user_cad = ctk.CTkEntry(cadastro_win, placeholder_text="Usuário", width=300, height=40)
    entry_user_cad.pack(pady=10)
    entry_pass_cad = ctk.CTkEntry(cadastro_win, placeholder_text="Senha", show="*", width=300, height=40)
    entry_pass_cad.pack(pady=10)
    ctk.CTkButton(
        cadastro_win,
        text="Cadastrar",
        width=200, height=40,
        fg_color="#4CAF50",
        hover_color="#388E3C",
        command=lambda: messagebox.showinfo("Sucesso", f"Usuário '{entry_user_cad.get()}' cadastrado!")
    ).pack(pady=20)

# === FUNÇÃO: ALTERNAR TEMA ===
def alternar_tema():
    global modo_escuro
    modo_escuro = not modo_escuro
    if modo_escuro:
        ctk.set_appearance_mode("dark")
    else:
        ctk.set_appearance_mode("light")

# === TELA DE LOGIN ===
app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

# Frame esquerdo (login)
frame_left = ctk.CTkFrame(app, corner_radius=0, fg_color="#F5F5F5")
frame_left.grid(row=0, column=0, sticky="nsew")
frame_left.grid_rowconfigure(1, weight=2)
frame_left.grid_columnconfigure(0, weight=1)

login_container = ctk.CTkFrame(frame_left, fg_color="transparent")
login_container.grid(row=1, column=0, sticky="nsew")

ctk.CTkLabel(login_container, text="SUPERMERCADO", font=("Comfortaa", 35, "bold"), text_color="#3A3A3A").pack(pady=(40,50))
ctk.CTkLabel(login_container, text="BEM VINDO!", font=("Comfortaa", 40, "bold"), text_color="#3A3A3A").pack(pady=(0,10))
ctk.CTkLabel(login_container, text="Gerencie sua loja de forma prática e rápida", font=("Arial", 16,"bold"), text_color="#3A3A3A").pack(pady=(0,10))

entry_user = ctk.CTkEntry(login_container, placeholder_text="👤 Usuário", width=300, height=45, corner_radius=10)
entry_user.pack(pady=8)
entry_pass = ctk.CTkEntry(login_container, placeholder_text="🔒 Senha", show="*", width=300, height=45, corner_radius=10)
entry_pass.pack(pady=8)

ctk.CTkButton(
    login_container,
    text="Esqueceu sua senha?",
    fg_color="transparent",
    hover_color="#E8E8E8",
    text_color="#3A3A3A",
    command=lambda: messagebox.showinfo("Recuperar senha", "Funcionalidade em construção.")
).pack(pady=(5,15))

btn_login = ctk.CTkButton(login_container, text="Entrar", width=300, height=45, corner_radius=10, fg_color="#E28539", hover_color="#E2B539", command=on_login)
btn_login.pack(pady=8)

ctk.CTkButton(
    login_container,
    text="Cadastre-se",
    width=300, height=45,
    corner_radius=10,
    fg_color="transparent",
    hover_color="#E2B539",
    border_width=2,
    border_color="#E28539",
    text_color="#E28539",
    command=abrir_cadastro
).pack(pady=8)

# Frame direito (logo)
frame_right = ctk.CTkFrame(app, corner_radius=0, fg_color="#E28539")
frame_right.grid(row=0, column=1, sticky="nsew")
frame_right.grid_rowconfigure(1, weight=1)
frame_right.grid_columnconfigure(0, weight=1)

ctk.CTkButton(frame_right, text="⚙️", width=40, height=40, corner_radius=10, fg_color="white", hover_color="#818181", border_width=2, border_color="#3A3A3A", text_color="#3A3A3A").grid(row=0, column=0, sticky="ne", padx=20, pady=20)

frame_footer = ctk.CTkFrame(frame_right, corner_radius=0, fg_color="#E28539", height=80)
frame_footer.grid(row=2, column=0, sticky="ew")
frame_footer.grid_propagate(False)
ctk.CTkLabel(frame_footer, text="Política de Privacidade | Ajuda | Suporte\n\n📞 (91)98765-4321   🌐 www.projetoloja.com", text_color="#FFFFFF", font=("Arial",14,"bold")).pack(expand=True)

# === INICIA APLICATIVO ===
app.mainloop()