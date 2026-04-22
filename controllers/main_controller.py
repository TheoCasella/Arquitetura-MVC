# controllers/main_controller.py
from flask import render_template, request, jsonify
from models.livro import LivroModel

model = LivroModel()

def index_route():
    """Gerencia a página principal (View)"""
    return render_template('index.html')

def buscar_route():
    """Gerencia a API de busca (Lógica)"""
    query = request.args.get('q', '')
    resultados = model.buscar(query)
    return jsonify(resultados)

def checkout_route():
    """Gerencia o processamento de pagamento"""
    return jsonify({
        "status": "sucesso",
        "mensagem": "Pagamento via QR Code processado!",
        "codigo_pix": "00020126360014BR.GOV.BCB.PIX..."
    })