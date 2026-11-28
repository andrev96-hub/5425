from database.queries import (
    listar_produtos_db,
    inserir_produto_db,
    categoria_existe,
    obter_stock_atual_db,
    atualizar_stock_produto_db,
    registar_movimento_db,
    listar_movimentos_stock_db,
)


def listar_produtos():
    return listar_produtos_db()


def registar_produto(codigo_sku, nome, preco_unitario, categoria_id, stock_minimo=0, stock_atual=0):
    if not codigo_sku or not nome:
        raise ValueError("Código SKU e nome são obrigatórios.")

    if preco_unitario < 0:
        raise ValueError("O preço unitário não pode ser negativo.")

    if stock_minimo < 0 or stock_atual < 0:
        raise ValueError("O stock não pode ser negativo.")

    if not categoria_existe(categoria_id):
        raise ValueError("A categoria selecionada não existe.")

    inserir_produto_db(codigo_sku, nome, preco_unitario, categoria_id, stock_minimo, stock_atual)


def registar_movimento_stock(produto_id, tipo, quantidade, utilizador_id=None):
    tipo_limpo = str(tipo).strip().upper()

    if tipo_limpo not in ("ENTRADA", "SAIDA"):
        raise ValueError("Tipo de movimento inválido. Use ENTRADA ou SAIDA.")

    if not isinstance(quantidade, int) or isinstance(quantidade, bool) or quantidade <= 0:
        raise ValueError("A quantidade deve ser um número inteiro positivo.")

    stock_atual = obter_stock_atual_db(produto_id)
    if stock_atual is None:
        raise ValueError("Produto não encontrado.")

    if tipo_limpo == "ENTRADA":
        novo_stock = stock_atual + quantidade
    else:
        if quantidade > stock_atual:
            raise ValueError(
                f"Stock insuficiente para saída. Stock atual: {stock_atual}, pedido: {quantidade}."
            )
        novo_stock = stock_atual - quantidade

    atualizar_stock_produto_db(produto_id, novo_stock)
    registar_movimento_db(
        produto_id=produto_id,
        tipo=tipo_limpo,
        quantidade=quantidade,
        stock_anterior=stock_atual,
        stock_novo=novo_stock,
        utilizador_id=utilizador_id,
    )

    return novo_stock


def listar_movimentos_stock():
    return listar_movimentos_stock_db()