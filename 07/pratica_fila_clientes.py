import time

class Queue:
    def __init__(self):
        self.clientes = []

    def fila_vazia(self):
        return self.clientes == []
    
    def cliente_na_fila(self, nome_cliente):
        self.clientes.insert(0, nome_cliente)

    def atender_cliente(self):
        self.clientes.pop()

    def fila_atual(self):
        print(self.clientes)
    

fila_de_clientes = Queue()

clientela = ["Jorge", "Pedro", "Moisés"]

for c in clientela:
    fila_de_clientes.cliente_na_fila(c)


atendimentos = 0
while not fila_de_clientes.fila_vazia():
    fila_de_clientes.atender_cliente()
    atendimentos += 1

    if atendimentos == 3:
        print("Ninguém é de ferro, calma aí!")
        time.sleep(3)
    

fila_de_clientes.cliente_na_fila("Carlos")
fila_de_clientes.cliente_na_fila("Thais")