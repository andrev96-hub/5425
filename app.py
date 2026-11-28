import os
from flask import Flask, render_template, request, redirect, url_for, session
from services.auth import autenticar_utilizador
from services.stock import (
    listar_produtos,
    registar_produto,
    registar_movimento_stock,
    listar_movimentos_stock,
)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "chave_secreta_para_sessoes")


@app.route("/", methods=["GET", "POST"])
def login():
    erro = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        try:
            utilizador = autenticar_utilizador(username, password)
            session["user_id"] = utilizador["id"]
            session["username"] = utilizador["username"]
            session["perfil"] = utilizador["perfil"]

            if utilizador["perfil"] == "gestor":
                return redirect(url_for("painel_gestor"))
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
    if "user_id" not in session:
        return redirect(url_for("login"))

    erro = None
    if request.method == "POST":
        codigo_sku = request.form.get("codigo_sku", "").strip()
        nome = request.form.get("nome", "").strip()

        try:
            preco_unitario = float(request.form.get("preco_unitario", ""))
            categoria_id = int(request.form.get("categoria_id", ""))
            stock_minimo = int(request.form.get("stock_minimo", "0"))

            registar_produto(codigo_sku, nome, preco_unitario, categoria_id, stock_minimo)
            return redirect(url_for("ver_produtos"))
        except ValueError as e:
            if "could not convert" in str(e) or "invalid literal" in str(e):
                erro = "Preço, categoria e stock mínimo devem ser números válidos."
            else:
                erro = str(e)
        except Exception as e:
            erro = f"Erro ao registar produto: {e}"

    return render_template("registar_produtos.html", erro=erro)


@app.route("/gestor")
def painel_gestor():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if session.get("perfil") != "gestor":
        return redirect(url_for("painel_operador"))

    return (
        f"<h1>Painel do Gestor (Bem-vindo, {session['username']})</h1>"
        f"<a href='/produtos'>Ver Produtos</a> | "
        f"<a href='/produtos/novo'>Registar Produto</a> | "
        f"<a href='/stock/movimento'>Movimento de Stock</a> | "
        f"<a href='/stock/historico'>Histórico de Stock</a> | "
        f"<a href='/logout'>Terminar Sessão</a>"
    )


@app.route("/operador")
def painel_operador():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if session.get("perfil") != "operador":
        return redirect(url_for("painel_gestor"))

    return (
        f"<h1>Painel do Operador (Bem-vindo, {session['username']})</h1>"
        f"<a href='/produtos'>Ver Produtos</a> | "
        f"<a href='/produtos/novo'>Registar Produto</a> | "
        f"<a href='/logout'>Terminar Sessão</a>"
    )


@app.route("/stock/movimento", methods=["GET", "POST"])
def movimento_stock():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if session.get("perfil") != "gestor":
        return redirect(url_for("ver_produtos"))

    produtos = listar_produtos()
    erro = None

    if request.method == "POST":
        try:
            produto_id = int(request.form.get("produto_id", ""))
            tipo = request.form.get("tipo", "").strip()
            quantidade = int(request.form.get("quantidade", ""))
            utilizador_id = session.get("user_id")

            registar_movimento_stock(produto_id, tipo, quantidade, utilizador_id=utilizador_id)
            return redirect(url_for("ver_produtos"))
        except ValueError as e:
            if "invalid literal" in str(e):
                erro = "Seleciona um produto e introduz uma quantidade inteira válida."
            else:
                erro = str(e)
        except Exception as e:
            erro = f"Erro ao registar movimento: {e}"

    return render_template(
        "movimento_stock.html",
        produtos=produtos,
        erro=erro,
        perfil=session.get("perfil"),
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/stock/historico")
def historico_stock():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if session.get("perfil") != "gestor":
        return redirect(url_for("ver_produtos"))

    movimentos = listar_movimentos_stock()
    return render_template(
        "historico_stock.html",
        movimentos=movimentos,
        perfil=session.get("perfil"),
    )


if __name__ == "__main__":
    app.run(debug=True)