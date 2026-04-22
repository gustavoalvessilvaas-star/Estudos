import sqlite3

# Conexão com o banco de dados
con = sqlite3.connect('Banco.db')
cursor = con.cursor()

# Criação da tabela, se não existir
cursor.execute("""
CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    disciplina TEXT NOT NULL,
    prazo TEXT NOT NULL,
    status TEXT NOT NULL
)
""")
con.commit()

def marcar_concluida():
    id_tarefa = input("Informe o ID da tarefa a ser marcada como concluída: ")
    cursor.execute("UPDATE tarefas SET status = 'Concluída' WHERE id = ?", (id_tarefa,))
    con.commit()
    print("Tarefa marcada como concluída!")

def excluir_tarefa():
    id_tarefa = input("Informe o ID da tarefa a ser excluída: ")
    cursor.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    con.commit()
    print("Tarefa excluída com sucesso!")

def listar_tarefas():
    cursor.execute("SELECT * FROM tarefas")
    tarefas = cursor.fetchall()
    print("\nTarefas:")
    for tarefa in tarefas:
        print(f"ID: {tarefa[0]}, Disciplina: {tarefa[1]}, Prazo: {tarefa[2]}, Status: {tarefa[3]}")
    print()

def menu():
    while True:
        print("\Menu:")
        print("1. Adicionar nova tarefa")
        print("2. Listar tarefas")
        print("3. Marcar tarefa como concluída")
        print("4. Excluir tarefa")
        print("5. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            disciplina = input("Informe a disciplina: ")
            prazo = input("Informe o prazo (DD-MM-AAAA): ")
            status = input("Informe o status (Pendente/Concluída): ")
            cursor.execute("INSERT INTO tarefas (disciplina, prazo, status) VALUES (?, ?, ?)", 
                           (disciplina, prazo, status))
            con.commit()
            print("Tarefa adicionada com sucesso!")
        elif opcao == '2':
            listar_tarefas()
        elif opcao == '3':
            listar_tarefas()
            marcar_concluida()
        elif opcao == '4':
            listar_tarefas()
            excluir_tarefa()
        elif opcao == '5':
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida! Tente novamente.")

menu()

# Fechando a conexão com o banco de dados
cursor.close()
con.close()