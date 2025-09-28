"""
Módulo principal do sistema PDV do supermercado.

Este módulo implementa a interface de linha de comando para o operador do caixa,
permitindo iniciar atendimentos, adicionar itens à venda, finalizar vendas, exibir notas fiscais
e gerar relatórios de fechamento do caixa. Utiliza as funções e classes dos módulos internos.
"""
import sys

from pycparser.ply.yacc import resultlimit
from tabulate import tabulate
from pdv import *
from pdv import database, services, models
from pdv.models import *

def exibir_nota_fiscal(venda: Venda):
    """
    Exibe a nota fiscal detalhada de uma venda para o cliente.

    Mostra os itens comprados, quantidade, preço unitário, subtotal de cada item e o total da venda.

    Args:
        venda (Venda): Instância da venda a ser exibida.
    """
    print("\n" + "="*40)
    print(f"    NOTA FISCAL - Cliente {venda.cliente_id}")
    print("="*40)

    tabela_itens = []

    for item in venda.itens:
        tabela_itens.append([
            item.produto.id,
            item.produto.nome,
            item.quantidade,
            f"R$ {item.produto.preco:.2f}",
            f"R$ {item.subtotal:.2f}"
        ])

    headers = ["ID", "Produto", "Quantidade", "Preço Unitário", "Subtotal"]
    print(tabulate(tabela_itens, headers=headers, tablefmt="fancy_grid"))

    print("-" * 40)
    print(f"Total a pagar: R$ {venda.total:.2f}")
    print("="*40 + "\n")

def exibir_relatorio_fechamento(caixa: Caixa, produtos: list[Produto]):
    """
    Exibe o relatório de fechamento do caixa ao final do expediente.

    Mostra todas as vendas realizadas, o total geral apurado e os produtos que ficaram sem estoque.

    Args:
        caixa (Caixa): Instância do caixa com as vendas realizadas.
        produtos (list[Produto]): Lista de produtos disponíveis.
    """
    print("\n" + "="*50)
    print("    RELATÓRIO DE FECHAMENTO DO CAIXA")
    print("="*50)

    tabela_vendas = [[v.cliente_id, f"R$ {v.total:.2f}"] for v in caixa.vendas]
    print("\n--- Vendas Realizadas ---")
    print(tabulate(tabela_vendas, headers=["Cliente ID", "Total Venda"], tablefmt="grid"))
    print(f"\nTOTAL GERAL DE VENDAS: R$ {caixa.total_apurado:.2f}")

    produtos_sem_estoque = [p for p in produtos if p.quantidade_estoque == 0]
    if produtos_sem_estoque:
        print("\n--- Produtos sem estoque ---")
        tabela_estoque = [[p.id, p.nome] for p in produtos_sem_estoque]
        print(tabulate(tabela_estoque, headers=["ID", "Produto"], tablefmt="grid"))

    print("\n" + "="*50)

def main():
    """
    Função principal do sistema PDV.

    Realiza o fluxo de operação do caixa: carrega produtos, abre o caixa, inicia atendimentos,
    adiciona itens às vendas, finaliza vendas, exibe notas fiscais e gera relatório de fechamento.
    """
    produtos_disponiveis = database.carregar_produtos()
    if not produtos_disponiveis:
        print("Erro: Nenhum produto disponível. Encerrando o sistema.")
        sys.exit(1)

    caixa = services.abrir_caixa()
    print("Caixa aberto com sucesso!")

    while caixa.aberto:
        print("\n[1] Iniciar Atendimento [2] Fechar Caixa")
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            venda_atual = services.iniciar_atendimento(caixa)

            while True:
                id_produto_str = input("Digite o ID do produto (ou 'f' para finalizar): ")
                if id_produto_str.lower() == 'f':
                    break

                qtd_str = input("Digite a quantidade: ")

                try:
                    id_produto = int(id_produto_str)
                    quantidade = int(qtd_str)
                except ValueError:
                    print("Erro: ID e quantidade devem ser números inteiros.")
                    continue

                resultado = services.adicionar_item(venda_atual, produtos_disponiveis, id_produto, quantidade)
                print(resultado)

            services.finalizar_atendimento(caixa, venda_atual)
            if venda_atual.itens:
                exibir_nota_fiscal(venda_atual)

        elif escolha == '2':
            exibir_relatorio_fechamento(caixa, produtos_disponiveis)
            database.salvar_produtos(produtos_disponiveis)
            print("Caixa fechado. Sistema encerrado.")
            caixa.aberto = False

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()