# Sistema de Ponto de Venda (PDV) para Supermercado - CLI

![Status](https://img.shields.io/badge/status-conclu%C3%ADdo-green)

## 📝 Descrição

Este projeto é um sistema de Ponto de Venda (PDV) baseado em linha de comando (CLI), desenvolvido em Python. Ele simula as operações de um caixa de supermercado, incluindo o registro de vendas por cliente, controle de estoque de produtos e geração de relatórios de fechamento.

Este foi um projeto desenvolvido como trabalho final da faculdade, com o objetivo de aplicar conceitos fundamentais de engenharia de software, como arquitetura em camadas, separação de responsabilidades e modelagem de dados.

## ✨ Features

- **Gestão de Sessão de Caixa:** Abertura e fechamento do caixa.
- **Múltiplos Atendimentos:** Capacidade de processar vendas para múltiplos clientes em uma única sessão.
- **Controle de Estoque:** Leitura do estoque inicial de um arquivo `produtos.csv` e baixa automática a cada venda.
- **Validação de Dados:** Verificação de existência de produtos e quantidade válida.
- **Geração de Relatórios:**
  - Emissão de nota fiscal individual por cliente.
  - Relatório de fechamento com o total de vendas e produtos com estoque zerado.
- **Persistência de Dados:** O estado final do estoque é salvo de volta no arquivo `produtos.csv` ao fechar o caixa.

## 🚀 Tecnologias Utilizadas

- **Python 3**
- **Biblioteca `tabulate`:** Para formatação de tabelas e relatórios no console.

## ⚙️ Como Executar o Projeto

Siga os passos abaixo para executar o sistema em sua máquina local.

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/MatheusSantos285/sistema-pdv-python.git
   cd sistema-pdv-python
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # Linux / macOS
   python -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute o programa:**
   ```bash
   python -m pdv.main
   ```

## 🏛️ Arquitetura do Projeto

O projeto foi estruturado utilizando uma arquitetura em camadas para garantir a separação de responsabilidades, facilitando a manutenção e a escalabilidade do código.

- `main.py`: **Camada de Apresentação (UI)** - Responsável por toda a interação com o usuário no terminal.
- `services.py`: **Camada de Serviço** - Contém a lógica de negócio e as regras do sistema.
- `database.py`: **Camada de Acesso a Dados** - Gerencia a leitura e a escrita do arquivo `produtos.csv`.
- `models.py`: **Camada de Modelo** - Define as estruturas de dados (classes) do projeto, como `Produto`, `Venda` e `Caixa`.

## 👨‍💻 Autor

Feito por **[Matheus Felipe Alves Santos]**.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/matheus-santos-ti541/)