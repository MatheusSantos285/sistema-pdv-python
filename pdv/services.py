"""
Módulo de serviços do PDV do supermercado.

Este módulo contém funções para manipulação do caixa, atendimento ao cliente,
adicionar itens à venda e finalizar o atendimento, utilizando as classes do sistema.
"""
from .models import *

def abrir_caixa():
    """
    Cria e retorna uma nova instância de Caixa.

    Returns:
        Caixa: Instância do caixa aberto.
    """
    return Caixa()

def iniciar_atendimento(caixa: Caixa):
    """
    Inicia o atendimento de um novo cliente, incrementando o número do cliente
    e criando uma nova venda associada a esse cliente.

    Args:
        caixa (Caixa): Instância do caixa em operação.

    Returns:
        Venda: Instância da venda iniciada para o cliente atual.
    """
    caixa.numero_cliente_atual += 1
    venda_atual = Venda(cliente_id=caixa.numero_cliente_atual)
    print(f"Iniciando atendimento do cliente {venda_atual.cliente_id}")
    return venda_atual

def adicionar_item(venda_atual: Venda, produtos: list[Produto], produto_id: int, quantidade: int):
    """
    Adiciona um item à venda atual, verificando se o produto existe, se há estoque suficiente
    e se a quantidade é válida. Atualiza o estoque do produto e adiciona o item à venda.

    Args:
        venda_atual (Venda): Venda em andamento.
        produtos (list[Produto]): Lista de produtos disponíveis.
        produto_id (int): Identificador do produto a ser adicionado.
        quantidade (int): Quantidade do produto a ser adicionada.

    Returns:
        str: Mensagem de sucesso ou erro.
    """
    if quantidade <= 0:
        return "Erro: A quantidade deve ser maior que zero."

    produto_encontrado = None
    for produto in produtos:
        if produto.id == produto_id:
            produto_encontrado = produto
            break
    if not produto_encontrado:
        return f"Erro: Produto com ID {produto_id} não encontrado."

    if produto_encontrado.quantidade_estoque < quantidade:
        return f"Erro: Estoque insuficiente para o produto '{produto_encontrado.nome}'. Estoque disponível: {produto_encontrado.quantidade_estoque}."

    produto_encontrado.quantidade_estoque -= quantidade
    item = ItemVenda(produto=produto_encontrado, quantidade=quantidade)
    venda_atual.adicionar_item(item)

    return f"Item adicionado: {item.produto.nome}, Qtd: {item.quantidade}, Subtotal: R${item.subtotal:.2f}"

def finalizar_atendimento(caixa: Caixa, venda_atual: Venda):
    """
    Finaliza o atendimento do cliente, adicionando a venda ao caixa se houver itens.
    Caso não haja itens, cancela o atendimento.

    Args:
        caixa (Caixa): Instância do caixa em operação.
        venda_atual (Venda): Venda em andamento para o cliente atual.
    """
    if not venda_atual.itens:
        print("Erro: Nenhum item adicionado à venda. Atendimento cancelado.")
        return

    caixa.adicionar_venda(venda_atual)
    print(f"--- Atendimento do Cliente {venda_atual.cliente_id} finalizado. Total: R${venda_atual.total:.2f} ---")
