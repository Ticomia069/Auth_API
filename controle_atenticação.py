from flask import request, jsonify
from .moldelos.py import User
from .funcoes_aux.py import( hash_senha, verificar_senha, gerar_token, verificar_token)

def registrar_usuario():
    data = request.get_json()
    # Verifica se os dados necessários foram fornecidos
    nome = data.get('nome')
    email = data.get('email')
    senha = data.get('senha')

    if not nome or not email or not senha:
        return jsonify({"error": "Todos os campos são obrigatórios"}), 400

    if User.find_by_email(email):
        return jsonify({"error": "Usuário já existe"}), 409
    

    senha_hashed = hash_senha(senha)
    user_id = User.create(data['nome'], data['email'], senha_hashed)

    return jsonify({"message": "Usuário registrado com sucesso", "user_id": str(user_id)}), 201

    def login_usuario():
    
    data = request.get_json()
    email = User.find_by_email('email')

    if not user or not verificar_senha(data['senha'], user['senha']):
        return jsonify({"error": "Credenciais inválidas"}), 401
    token = gerar_token(user['_id'])
    return jsonify({"message": "Login bem-sucedido", "token": token}),
