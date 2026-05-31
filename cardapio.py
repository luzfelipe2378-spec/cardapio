class Prato:
    def __init__(self, nome_do_prato, descricao, foto):
        self.nome_do_prato = nome_do_prato
        self.descricao = descricao
        self.foto = foto

class Cardapio:
    def __init__ (self, nome_prato, descricao, preco, num_pedido):
        self.preco = preco
        self.descricao = descricao
        self.nome_prato = nome_prato
        self.num_pedido = num_pedido
        self.cardapio = []
        self.cardapio.append(self)

class Restaurante:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone

    def realizar_pedido(self, num_prato,num_pedido, preco, cliente, endereco):
        self.cliente = cliente
        self.num_prato = num_prato
        if self.num_prato not in self.cardapio:
            raise ValueError("Prato não existe")
        self.endereco = endereco
        self.preco = preco
        self.num_pedido = num_pedido

    def finalizar_pedido(self, cliente, endereco, preco_final, num_pedido):
        self.cliente = cliente
        self.endereco = endereco
        self.preco_final = preco_final
        self.num_pedido = num_pedido