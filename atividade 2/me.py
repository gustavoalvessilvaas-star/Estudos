import tkinter as tk
import tkinter as tk

# Lista para armazenar registros
registros = []

def salvar():
    nome = entry_nome.get()
    categoria = entry_categoria.get()
    nota = entry_nota.get()
    observacao = entry_observacao.get()
    if nome and categoria and nota and observacao:
        registro = f"Nome: {nome}, Categoria: {categoria}, Nota: {nota}, Observação: {observacao}"
        registros.append(registro)
        # Limpar campos
        entry_nome.delete(0, tk.END)
        entry_categoria.delete(0, tk.END)
        entry_nota.delete(0, tk.END)
        entry_observacao.delete(0, tk.END)

def listar():
    listbox.delete(0, tk.END)
    for reg in registros:
        listbox.insert(tk.END, reg)

# Janela principal
janela = tk.Tk()
janela.title("Cultura e Lazer")

# Campos
tk.Label(janela, text="Nome da Obra:").grid(row=0, column=0, sticky="w")
entry_nome = tk.Entry(janela)
entry_nome.grid(row=0, column=1)

tk.Label(janela, text="Categoria:").grid(row=1, column=0, sticky="w")
entry_categoria = tk.Entry(janela)
entry_categoria.grid(row=1, column=1)

tk.Label(janela, text="Nota:").grid(row=2, column=0, sticky="w")
entry_nota = tk.Entry(janela)
entry_nota.grid(row=2, column=1)

tk.Label(janela, text="Observação:").grid(row=3, column=0, sticky="w")
entry_observacao = tk.Entry(janela)
entry_observacao.grid(row=3, column=1)

# Botões
tk.Button(janela, text="Salvar", command=salvar).grid(row=4, column=0)
tk.Button(janela, text="Listar Registros", command=listar).grid(row=4, column=1)

# Listbox para exibir registros
listbox = tk.Listbox(janela, width=50, height=10)
listbox.grid(row=5, column=0, columnspan=2)

janela.mainloop()