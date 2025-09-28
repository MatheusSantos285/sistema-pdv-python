"""
Módulo de acesso ao banco de dados de produtos do supermercado.

Este módulo fornece funções para carregar e salvar produtos em um arquivo CSV,
utilizando a classe Produto definida em models.py.
"""
import csv
from .models import Produto

ARQUIVO_PRODUTOS = "data/produtos.csv"


def carregar_produtos():
    """
    Carrega a lista de produtos do arquivo CSV.

    Lê o arquivo definido em ARQUIVO_PRODUTOS, cria instâncias de Produto para cada linha
    e retorna uma lista desses produtos. Caso o arquivo não exista, retorna uma lista vazia.

    Returns:
        list[Produto]: Lista de produtos carregados do arquivo.
    """
    produtos = []
    try:
        with open(ARQUIVO_PRODUTOS, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)  # Pula o cabeçalho
            for row in reader:
                produto = Produto(id=row[0], nome=row[1], preco=row[2], estoque=row[3])
                produtos.append(produto)
    except FileNotFoundError:
        print(f"Arquivo {ARQUIVO_PRODUTOS} não encontrado.")
        return []

    print (f"{len(produtos)} produtos carregados.")
    return produtos


def salvar_produtos(produtos: list[Produto]):
    """
    Salva a lista de produtos no arquivo CSV.

    Escreve os dados dos produtos no arquivo definido em ARQUIVO_PRODUTOS,
    sobrescrevendo o conteúdo anterior. Cada produto é salvo em uma linha.

    Args:
        produtos (list[Produto]): Lista de produtos a serem salvos.
    """
    try:
        with open(ARQUIVO_PRODUTOS, mode='w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['id', 'nome', 'preco', 'estoque'])  # Cabeçalho
            for produto in produtos:
                writer.writerow([produto.id, produto.nome, produto.preco, produto.quantidade_estoque])
        print(f"{len(produtos)} produtos salvados.")
    except Exception as e:
        print(f"Erro ao salvar produtos: {e}")