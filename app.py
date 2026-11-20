from flask import Flask, render_template, request, redirect, url_for, session
from services.auth import autenticar_utilizador
from services.stock import listar_produtos, registar_produto

app = Flask(__name__)
app.secret_key = "chave_secreta_para_sessoes"

@app.route("/", methods=["GET", "POST"])
def login():
    erro = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        try:
            utilizador = autenticar_utilizador(username, password)
            session["user_id"] = utilizador["id"]
            session["username"] = utilizador["username"]
            session["perfil"] = utilizador["perfil"]
            
            if utilizador["perfil"] == "gestor":
                return redirect(url_for("painel_gestor"))
            else:
                return redirect(url_for("painel_operador"))
                
        except ValueError as e:
            erro = str(e)
            
    return render_template("login.html", erro=erro)

@app.route("/produtos")
def ver_produtos():
    if "user_id" not in session:
        return redirect(url_for("login"))
    
    produtos = listar_produtos()
    return render_template("produtos.html", produtos=produtos, perfil=session.get("perfil"))

@app.route("/produtos/novo", methods=["GET", "POST"])
def novo_produto():
    if "user_id" not in session or session.get("perfil") != "gestor":
        return redirect(url_for("ver_produtos"))
    
    erro = None
    if request.method == "POST":
        nome = request.form.get("nome")
        descricao = request.form.get("descricao")
        quantidade = int(request.form.get("quantidade", 0))
        preco = float(request.form.get("preco", 0.0))
        categoria = request.form.get("categoria")
        
        try:
            registar_produto(nome, descricao, quantidade, preco, categoria)
            return redirect(url_for("ver_produtos"))
        except Exception as e:
            erro = f"Erro ao registar produto: {e}"
            
    return render_template("registar_produto.html", erro=erro)

@app.route("/gestor")
def painel_gestor():
    if "user_id" not in session or session.get("perfil") != "gestor":
        return redirect(url_for("login"))
    return "<h1>Painel do Gestor (Bem-vindo, " + session["username"] + ")</h1><a href='/logout'>Terminar Sessão</a>"

@app.route("/operador")
def painel_operador():
    if "user_id" not in session or session.get("perfil") != "operador":
        return redirect(url_for("login"))
    return "<h1>Painel do Operador (Bem-vindo, " + session["username"] + ")</h1><a href='/logout'>Terminar Sessão</a>"

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)