
import tkinter as tk
from tkinter import messagebox, ttk
import subprocess
import os

ARQUIVO = "alunos.txt"

def chamar_cadastro_c():
	# Executa o programa C para garantir que o arquivo existe e está atualizado
	if os.path.exists("cadastro_aluno.c") and not os.path.exists("cadastro_aluno"):
		subprocess.run(["gcc", "cadastro_aluno.c", "-o", "cadastro_aluno"])
	if os.path.exists("cadastro_aluno"):
		subprocess.run(["./cadastro_aluno"], input=b"0\n", check=False)

def cadastrar():
	nome = entry_nome.get().replace(";", " ")
	try:
		npi = float(entry_npi.get())
		np2 = float(entry_np2.get())
		pim = float(entry_pim.get())
	except ValueError:
		messagebox.showerror("Erro", "Notas devem ser números.")
		return
	# Adiciona o aluno ao arquivo
	with open(ARQUIVO, "a") as f:
		f.write(f"{nome};{npi};{np2};{pim}\n")
	atualizar_lista()
	entry_nome.delete(0, tk.END)
	entry_npi.delete(0, tk.END)
	entry_np2.delete(0, tk.END)
	entry_pim.delete(0, tk.END)

def atualizar_lista():
	alunos = []
	if os.path.exists(ARQUIVO):
		with open(ARQUIVO, "r") as f:
			for linha in f:
				partes = linha.strip().split(";")
				if len(partes) == 4:
					nome, npi, np2, pim = partes
					try:
						npi = float(npi)
						np2 = float(np2)
						pim = float(pim)
						media = (npi + np2 + pim) / 3.0
						status = "Aprovado" if media >= 6.0 else "Reprovado"
						alunos.append((nome, npi, np2, pim, media, status))
					except ValueError:
						continue
	for i in tree.get_children():
		tree.delete(i)
	for idx, aluno in enumerate(alunos, 1):
		tree.insert('', 'end', values=(idx, aluno[0], aluno[1], aluno[2], aluno[3], f"{aluno[4]:.2f}", aluno[5]))

chamar_cadastro_c()


root = tk.Tk()
root.title("Cadastro de Alunos")
root.resizable(True, True)

frame = tk.Frame(root, bg="#f0f0f0", bd=2, relief=tk.RIDGE)
frame.pack(padx=0, pady=0, fill=tk.BOTH, expand=True)

frame.rowconfigure(0, weight=1)
frame.rowconfigure(1, weight=1)
frame.rowconfigure(2, weight=1)
frame.rowconfigure(3, weight=1)
frame.rowconfigure(4, weight=1)
frame.rowconfigure(5, weight=10)
frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=3)

tk.Label(frame, text="Nome:", anchor='w').grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
entry_nome = tk.Entry(frame, font=("Arial", 12))
entry_nome.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)

tk.Label(frame, text="NPI:", anchor='w').grid(row=1, column=0, sticky='nsew', padx=5, pady=5)
entry_npi = tk.Entry(frame, font=("Arial", 12))
entry_npi.grid(row=1, column=1, sticky='nsew', padx=5, pady=5)

tk.Label(frame, text="NP2:", anchor='w').grid(row=2, column=0, sticky='nsew', padx=5, pady=5)
entry_np2 = tk.Entry(frame, font=("Arial", 12))
entry_np2.grid(row=2, column=1, sticky='nsew', padx=5, pady=5)

tk.Label(frame, text="PIM:", anchor='w').grid(row=3, column=0, sticky='nsew', padx=5, pady=5)
entry_pim = tk.Entry(frame, font=("Arial", 12))
entry_pim.grid(row=3, column=1, sticky='nsew', padx=5, pady=5)

tk.Button(frame, text="Cadastrar", command=cadastrar, font=("Arial", 12), bg="#d0ffd0").grid(row=4, column=0, columnspan=2, sticky='nsew', padx=5, pady=10)

cols = ("#", "Nome", "NPI", "NP2", "PIM", "Média", "Status")
tree = ttk.Treeview(frame, columns=cols, show='headings')
for col in cols:
	tree.heading(col, text=col)
	tree.column(col, anchor='center')
tree.grid(row=5, column=0, columnspan=2, sticky='nsew', padx=5, pady=5)

atualizar_lista()
root.mainloop()
