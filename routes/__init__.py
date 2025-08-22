from .calculadora import verifica_bp
from .calculadora import homeplay_bp

def init_app(app):
    app.register_blueprint(verifica_bp)
    app.homeplay_blueprint(homeplay_bp)
