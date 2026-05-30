class Tarefas:
    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, tarefa):
        self.tarefas.append(tarefa)

    def quantidade_tarefas(self):
        return len(self.tarefas)


lista = Tarefas()
lista.adicionar_tarefa("Estudar")
lista.adicionar_tarefa("Fazer atividade")

print(lista.quantidade_tarefas())
