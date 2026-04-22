# models/livro.py

class LivroModel:
    def __init__(self):
        # Simulação de Banco de Dados
        self.livros_db = [
            {"id": 1, "titulo": "Dom Casmurro", "autor": "Machado de Assis", "preco": 45.90},
            {"id": 2, "titulo": "Memórias Postumas", "autor": "Machado de Assis", "preco": 39.90},
            {"id": 3, "titulo": "O Cortiço", "autor": "Aluísio Azevedo", "preco": 35.00},
            {"id": 4, "titulo": "Quincas Borba", "autor": "Machado de Assis", "preco": 42.00}
        ]

    def buscar(self, termo):
        if not termo:
            return self.livros_db

        termo = termo.lower()
        return [
            livro for livro in self.livros_db
            if termo in livro['titulo'].lower() or termo in livro['autor'].lower()
        ]