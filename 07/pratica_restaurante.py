import random

class Queue:
    def __init__(self):
        self.pedidos = []

    def sem_pedidos(self):
        return self.pedidos == []
    
    def preparar(self, pedido):
        self.pedidos.insert(0, pedido)

    def entregar(self):
        print("Pedido entregue:", self.pedidos[-1])
        self.pedidos.pop()

    def lista_de_pedidos(self):
        print(self.pedidos)

menu = ["Macarrão Bolonhesa", "Batata com Carne", "Parmegiana", "Arroz com Frango", "Feijoada", "Salada Caesar"]
pedidos = Queue()

num_pedidos = 0

while num_pedidos != 10:

    pedido = random.choice(menu)
    
    pedidos.preparar(pedido)
    num_pedidos += 1


while not pedidos.sem_pedidos():
    pedidos.entregar()