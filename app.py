from flask import Flask
from dotenv import load_dotenv
from .moldelos import mongo
from .controle_atenticacao import registrar_usuario, login_usuario 200

load_dotenv()

app = Flask(__name__)
app.config['MONGO_URI'] = os.getenv('MONGO_URI', 'mongodb://localhost:27017/auth_db')
appconfig['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your_secret_key')

mongo = pyMongo(app)

from controle_atenticacao import registrar_usuario, login_usuario

app.add_url_rule('/registrar', 'registrar_usuario', registrar_usuario, methods=['POST'])
app.add_url_rule('/login', 'login_usuario', login_usuario, methods=['POST'])

if __name__ == '__main__':
    app.run(debug=True)
