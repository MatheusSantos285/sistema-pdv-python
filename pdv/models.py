class Produto:
    """
    Representa um produto disponível para venda no supermercado.

    Atributos:
        id (int): Identificador único do produto.
        nome (str): Nome do produto.
        preco (float): Preço unitário do produto.
        quantidade_estoque (int): Quantidade disponível em estoque.
    """
    def __init__(self, id, nome, preco, estoque):
        """
        Inicializa um novo produto.

        Args:
            id (int): Identificador do produto.
            nome (str): Nome do produto.
            preco (float): Preço unitário do produto.
            estoque (int): Quantidade disponível em estoque.
        """
        self.id = int(id)
        self.nome = nome
        self.preco = float(preco)
        self.quantidade_estoque = int(estoque)

    def __repr__(self):
        """
        Retorna uma representação legível do produto.
        """
        return f"ID: {self.id}, Nome: {self.nome}, Preço: R${self.preco:.2f}, Quantidade: {self.quantidade_estoque}"

class ItemVenda:
    """
    Representa um item de venda, ou seja, um produto vendido em determinada quantidade.

    Atributos:
        produto (Produto): Produto vendido.
        quantidade (int): Quantidade vendida.
        subtotal (float): Valor total do item (preço x quantidade).
    """
    def __init__(self, produto: Produto, quantidade: int):
        """
        Inicializa um novo item de venda.

        Args:
            produto (Produto): Produto vendido.
            quantidade (int): Quantidade vendida.
        """
        self.produto = produto
        self.quantidade = quantidade
        self.subtotal = produto.preco * quantidade

    def __repr__(self):
        """
        Retorna uma representação legível do item de venda.
        """
        return f"Item(Produto: {self.produto.nome}, Qtd: {self.quantidade}, Subtotal: R${self.subtotal:.2f})"

class Venda:
    """
    Representa uma venda realizada para um cliente.

    Atributos:
        cliente_id (int): Identificador do cliente.
        itens (list[ItemVenda]): Lista de itens vendidos.
        total (float): Valor total da venda.
    """
    def __init__(self, cliente_id: int):
        """
        Inicializa uma nova venda.

        Args:
            cliente_id (int): Identificador do cliente.
        """
        self.cliente_id = cliente_id
        self.itens = []
        self.total = 0.0

    def adicionar_item(self, item: ItemVenda):
        """
        Adiciona um item à venda e atualiza o total.

        Args:
            item (ItemVenda): Item a ser adicionado.
        """
        self.itens.append(item)
        self.calcular_total()

    def calcular_total(self):
        """
        Calcula o valor total da venda somando os subtotais dos itens.
        """
        self.total = sum(item.subtotal for item in self.itens)

    def __repr__(self):
        """
        Retorna uma representação legível da venda.
        """
        return f"Venda(Cliente: {self.cliente_id}, Total: R${self.total:.2f})"

class Caixa:
    """
    Representa o caixa do supermercado, responsável por registrar as vendas e o total apurado.

    Atributos:
        vendas (list[Venda]): Lista de vendas realizadas.
        numero_cliente_atual (int): Número do cliente atual sendo atendido.
        total_apurado (float): Valor total apurado no caixa.
        aberto (bool): Indica se o caixa está aberto ou fechado.
    """
    def __init__(self):
        """
        Inicializa um novo caixa.
        """
        self.vendas = []
        self.numero_cliente_atual = 0
        self.total_apurado = 0.0
        self.aberto = True

    def adicionar_venda(self, venda: Venda):
        """
        Adiciona uma venda ao caixa e atualiza o total apurado.

        Args:
            venda (Venda): Venda a ser adicionada.
        """
        self.vendas.append(venda)
        self.total_apurado += venda.total

    def __repr__(self):
        """
        Retorna uma representação legível do caixa.
        """
        status = "Aberto" if self.aberto else "Fechado"
        return f"Caixa(Status: {status}, Total Apurado: R${self.total_apurado:.2f})"
