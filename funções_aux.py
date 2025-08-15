import bcryopt
import jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext
import os
# Configurações do bcrypt

bcrypt_context = CryptContext(shemes=["bcrypt"],default="bcrypt")

def hash_senha(senha):
    # Função para hashear a senha
    return bcrypt_context.hash(senha)

def verificar_senha(senha, senha_hashed):
    # Função para verificar a senha
    return bcrypt_context.verify(senha, senha_hashed)

def gerar_token(usuario_id: str) -> str:
    # Função para gerar um token JWT
    payload = {
        "sub": str(usuario_id), # ID do usuário
        "exp": datetime.utcnow() + timedelta(days=1) # Token expira em 1 dia
    }
    return jwt.encode(payload, os.getenv("SECRET_KEY"), algorithm="HS256")

def verificar_token(token: str) -> dict:
    # Função para verificar o token JWT
    try:
        payload = jwt.decode(token, os.getenv("SECRET_KEY"), algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        return {"error": "Token expirado"}
    except jwt.InvalidTokenError: # Token inválido
        return {"error": "Token inválido"}
    