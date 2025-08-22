from flask import Blueprint, render_template, request
import json

verifica_bp = Blueprint("verifica", __name__)
homeplay_bp= Blueprint("home",__name__)

@verifica_bp.route("/cad", methods=["GET", "POST"])
def home():
    erro = None
    mensagem = None

    if request.method == "POST":
        usuario_digitado = request.form.get("usuario")
        senha_digitada = request.form.get("senha")

        if not usuario_digitado or not senha_digitada:
            erro = "Preencha usuário e senha!"
        else:
            with open("BancoDados.json", "r", encoding="utf-8") as f:
                banco = json.load(f)

            usuario_chave = usuario_digitado.lower()
            if usuario_chave in banco:
                usuario_db = banco[usuario_chave]["Usuario"]
                senha_db = banco[usuario_chave]["Senha"]
            
                if senha_digitada == senha_db:
                    mensagem = f"Bem-vindo, {usuario_db}!"
                else:
                    erro = "Senha incorreta!"
            else:
                erro = "Usuário não encontrado!"

    return render_template("home.html", erro=erro, mensagem=mensagem)

@homeplay_bp.route("/",methods=["GET", "POST"])
def homeplay():
   while True:
    with open ("GuardaPosts.json", "r", encoding="utf-8") as f:
                json.load(f)

    return render_template("index.html")

