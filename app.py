# app.py
from flask import Flask
from controllers.main_controller import index_route, buscar_route, checkout_route

app = Flask(__name__)

# Configuração das Rotas (Mapeamento para o Controller)
# Rota Principal - Atende o Dado 'acesso a página inicial' dos testes BDD
app.add_url_rule('/', view_func=index_route)

# API de Busca - Atende o Quando 'clico no botão de buscar' dos testes BDD
app.add_url_rule('/api/buscar', view_func=buscar_route, methods=['GET'])

# API de Checkout
app.add_url_rule('/api/checkout', view_func=checkout_route, methods=['POST'])

if __name__ == '__main__':
    # Roda o servidor no modo Debug para facilitar o desenvolvimento
    app.run(debug=True)