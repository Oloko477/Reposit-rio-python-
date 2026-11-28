import customtkinter

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")

janela = customtkinter.CTk()
janela.geometry("500x300")

nome_correto = "usuario"
senha_correta = "1234"

def abrir_tela():
    tela = customtkinter.CTkToplevel(janela)
    tela.geometry("600x300")

    texto = customtkinter.CTkLabel(tela, text=f"seja bem-vindo {nome_correto}")
    texto.pack(pady=50)

    texto2 = customtkinter.CTkLabel(tela, text="Este é meu pequeno projeto de login, ainda não está completo. Por enquanto, funciona apenas o login.")
    texto2.pack(pady=50)

    janela.withdraw()

def clique():
    nome_digitado = nome.get()
    senha_digitada = senha.get()

    if nome_digitado == "" or senha_digitada == "":
        mensagem.configure(text="Preencha todos os campos")


    elif nome_digitado == nome_correto and senha_digitada == senha_correta:
        mensagem.configure(text="Nome e senha corretos")
        abrir_tela()

    else:
        mensagem.configure(text="Nome ou senha incorretos")

texto = customtkinter.CTkLabel(janela, text= "Fazer login")
texto.pack(padx=10, pady=10)

nome = customtkinter.CTkEntry(janela, placeholder_text= "nome")
nome.pack(padx=10,pady=10)

senha = customtkinter.CTkEntry(janela, placeholder_text= "senha", show= "*")
senha.pack(padx=10,pady=10)

checkbox = customtkinter.CTkCheckBox(janela, text="lembrar login")
checkbox.pack(padx=10,pady=10)

botao = customtkinter.CTkButton(janela, text="Login", command=clique)
botao.pack(padx=10,pady=10)

mensagem = customtkinter.CTkLabel(janela, text="")
mensagem.pack(padx=10)


janela.mainloop()