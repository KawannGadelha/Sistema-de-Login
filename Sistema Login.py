import customtkinter as ctk

# Configuração aparência
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Criação da janela principal (Login)
app = ctk.CTk()
app.title("Sistema de Login")
app.geometry("300x420") 
app.resizable(False, False)

# Criação das funções de funcionalidades
def abrir_janela_principal():
    # Esconde a janela de login
    app.withdraw()
    
    # Cria a nova janela do sistema
    nova_janela = ctk.CTkToplevel(app)
    nova_janela.title("Bem-vindo ao Sistema")
    nova_janela.geometry("400x300")
    
    # Adiciona conteúdo na nova janela
    label_boas_vindas = ctk.CTkLabel(nova_janela, text="Você está logado!", font=("Arial", 20))
    label_boas_vindas.pack(pady=20)
    
    # Botão para fechar o sistema
    botao_sair = ctk.CTkButton(nova_janela, text="Sair / Fechar", command=app.destroy, fg_color="red")
    botao_sair.pack(pady=20)

def logar():
    email = campo_email.get()
    senha = campo_senha.get()
    
    # ALTERAÇÃO AQUI: Verificação dos dados solicitados
    if email == "kawannteste2012@gmail.com" and senha == "teste2012":
        label_aviso.configure(text="Login realizado com sucesso!", text_color="green")
        # Chama a função para abrir a nova janela após 1 segundo (1000ms)
        app.after(1000, abrir_janela_principal)
    else:
        label_aviso.configure(text="E-mail ou senha incorretos.", text_color="red")

def mostrar_senha():
    if checkbox_senha.get() == 1:
        campo_senha.configure(show="") # Mostra o texto normal
    else:
        campo_senha.configure(show="*") # Volta a esconder com *

# Criação dos campos
titulo = ctk.CTkLabel(app, text="Bem-vindo", font=("Arial", 20, "bold"))
titulo.pack(pady=20)

campo_email = ctk.CTkEntry(app, placeholder_text="Digite seu e-mail", width=250)
campo_email.pack(pady=10)

campo_senha = ctk.CTkEntry(app, placeholder_text="Digite sua senha", width=250, show="*")
campo_senha.pack(pady=10)

checkbox_senha = ctk.CTkCheckBox(app, text="Mostrar senha", command=mostrar_senha)
checkbox_senha.pack(pady=5)

botao_login = ctk.CTkButton(app, text="ENTRAR", width=250, command=logar)
botao_login.pack(pady=20)

label_aviso = ctk.CTkLabel(app, text="")
label_aviso.pack(pady=5)

# Iniciar a aplicação
app.mainloop()