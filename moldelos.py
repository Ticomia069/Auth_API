from flask_pymongo import pyMongo

mongo = pyMongo()

class User: # classe que representa um usuário
    @staticmethod
    def create(nome, email, senha):
        return mongo.db.users.insert_one({
            'nome': nome,
            'email': email,
            'senha': senha
        })

    @staticmethod
    def find_by_email(email):
        return mongo.db.users.find_one({'email': email})