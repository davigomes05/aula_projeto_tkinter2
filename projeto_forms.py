from tkinter import *
from tkinter import ttk
from tkinter import messagebox

janela = Tk()
janela.title("Cadastro de Pacientes")
janela.geometry("700x400")

abas = ttk.Notebook(janela)
abas.pack(fill="both", expand=True)

aba1 = Frame(abas)
abas.add(aba1, text="Cadastro de Pacientes")

aba2 = Frame(abas)
abas.add(aba2, text="Pacientes Cadastrados")

Label(aba1, text="Nome Completo").pack(pady=5)
entry_nome = Entry(aba1, width=40)
entry_nome.pack()

Label(aba1, text="CPF").pack(pady=5)
entry_cpf = Entry(aba1, width=40)
entry_cpf.pack()

Label(aba1, text="Data de Nascimento").pack(pady=5)
entry_data = Entry(aba1, width=40)
entry_data.pack()

Label(aba1, text="Telefone").pack(pady=5)
entry_telefone = Entry(aba1, width=40)
entry_telefone.pack()

Label(aba1, text="Email").pack(pady=5)
entry_email = Entry(aba1, width=40)
entry_email.pack()

Label(aba1, text="Convênio").pack(pady=5)
entry_convenio = Entry(aba1, width=40)
entry_convenio.pack()

Label(aba1, text="Contato de Emergência").pack(pady=5)
entry_contato = Entry(aba1, width=40)
entry_contato.pack()

Button(
    aba1,
    text="Cadastrados"
    bg="green",
    fg="white",
    width=20
).pack(pady=20)

colunas = ("Nome Completo", "CPF", "Data de Nascimento", "Telefone", "Email", "Convênio/SUS", "Contato de Emergência") 

janela.mainloop()
