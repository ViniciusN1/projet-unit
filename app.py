from flask import Flask
from routes.calculadora import verifica_bp
from routes.calculadora import homeplay_bp
app = Flask(__name__)
app.register_blueprint(verifica_bp)
app.register_blueprint(homeplay_bp)

if __name__ == "__main__":
    app.run(debug=True)
