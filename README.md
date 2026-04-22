# 📚 Livraria Digital MVP - Engenharia de Software (Versão MVC)

Este repositório contém o MVP de um aplicativo de livraria digital, refatorado para a arquitetura **MVC (Model-View-Controller)**. O projeto integra uma interface moderna, um backend funcional em Python (Flask) e testes de comportamento automatizados (Behave).

## 🏗️ Arquitetura MVC Implementada

A aplicação foi organizada para separar responsabilidades, facilitando a manutenção e a evolução do sistema:

* **Model (`models/livro.py`)**: Gerencia os dados e a lógica de negócio (como a filtragem de livros e busca detalhada).
* **View (`templates/index.html`)**: Interface do usuário construída com HTML e Tailwind CSS, responsável pela exibição dos dados e interação com o cliente.
* **Controller (`controllers/main_controller.py`)**: Atua como intermediário, recebendo requisições da View, processando-as via Model e retornando as respostas adequadas.

## 🎯 Funcionalidades do MVP

O protótipo demonstra o ciclo essencial de interação do usuário, validado por testes automatizados:

### 🔍 Busca Detalhada (Implementada via BDD)
* **Busca por Título ou Autor**: Filtragem dinâmica que localiza obras específicas através da API de busca.
* **Feedback em Tempo Real**: Atualização dinâmica da vitrine de livros via Fetch API, sem necessidade de recarregar a página.

### 🛒 Checkout e Pagamento
* **Fluxo de Compra**: Seleção de itens diretamente da interface de busca.
* **PIX**: Geração de QR Code simulado para processamento de pagamento instantâneo.

### 🛡️ Interações Adicionais
* **Favoritos**: Sistema visual para favoritar livros (UX Simulada para validação de interface no MVP).

## 📂 Estrutura do Repositório

```text
├── app.py                  # Ponto de entrada (Inicialização e Rotas)
├── models/                 # Camada de Dados (M)
│   └── livro.py
├── controllers/            # Camada de Controle (C)
│   └── main_controller.py
├── templates/              # Camada de Visualização (V)
│   └── index.html
├── static/                 # Arquivos Estáticos (CSS, Imagens)
├── features/               # Especificações BDD (Arquivos .feature)
│   └── steps/              # Implementação dos Testes em Python
└── README.md
```

## 🏁 Como Executar o Projeto

### 1. 📌 Instalação das Dependências

Certifique-se de ter o Python 3.x instalado e execute:

```bash
pip install flask behave requests
```
Acesse: http://127.0.0.1:5000

### 3. 🧪 Rodar os Testes BDD

Com o servidor rodando, abra um novo terminal e execute:

```bash
behave
```
## 👨‍💻 Autor

**Theo Casella**