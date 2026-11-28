import unittest
from unittest.mock import patch
from services.stock import registar_movimento_stock, registar_produto


class TestMovimentosStock(unittest.TestCase):

    @patch("services.stock.registar_movimento_db")
    @patch("services.stock.atualizar_stock_produto_db")
    @patch("services.stock.obter_stock_atual_db")
    def test_entrada_valida_atualiza_stock_e_regista_historico(
        self, mock_obter_stock, mock_atualizar_stock, mock_registar_mov
    ):
        mock_obter_stock.return_value = 10

        novo_stock = registar_movimento_stock(
            produto_id=1,
            tipo="entrada",
            quantidade=5,
            utilizador_id=2,
        )

        self.assertEqual(novo_stock, 15)
        mock_atualizar_stock.assert_called_once_with(1, 15)
        mock_registar_mov.assert_called_once_with(
            produto_id=1,
            tipo="ENTRADA",
            quantidade=5,
            stock_anterior=10,
            stock_novo=15,
            utilizador_id=2,
        )

    @patch("services.stock.registar_movimento_db")
    @patch("services.stock.atualizar_stock_produto_db")
    @patch("services.stock.obter_stock_atual_db")
    def test_saida_valida_atualiza_stock_e_regista_historico(
        self, mock_obter_stock, mock_atualizar_stock, mock_registar_mov
    ):
        mock_obter_stock.return_value = 10

        novo_stock = registar_movimento_stock(
            produto_id=1,
            tipo="SAIDA",
            quantidade=4,
            utilizador_id=1,
        )

        self.assertEqual(novo_stock, 6)
        mock_atualizar_stock.assert_called_once_with(1, 6)
        mock_registar_mov.assert_called_once_with(
            produto_id=1,
            tipo="SAIDA",
            quantidade=4,
            stock_anterior=10,
            stock_novo=6,
            utilizador_id=1,
        )

    @patch("services.stock.registar_movimento_db")
    @patch("services.stock.atualizar_stock_produto_db")
    @patch("services.stock.obter_stock_atual_db")
    def test_saida_maior_que_stock_lanca_erro_e_nao_altera_db(
        self, mock_obter_stock, mock_atualizar_stock, mock_registar_mov
    ):
        mock_obter_stock.return_value = 3

        with self.assertRaises(ValueError):
            registar_movimento_stock(
                produto_id=1,
                tipo="SAIDA",
                quantidade=5,
                utilizador_id=1,
            )

        mock_atualizar_stock.assert_not_called()
        mock_registar_mov.assert_not_called()

    @patch("services.stock.registar_movimento_db")
    @patch("services.stock.atualizar_stock_produto_db")
    @patch("services.stock.obter_stock_atual_db")
    def test_quantidade_zero_ou_negativa_lanca_erro(
        self, mock_obter_stock, mock_atualizar_stock, mock_registar_mov
    ):
        for qtd_invalida in (0, -2, True):
            with self.subTest(quantidade=qtd_invalida):
                with self.assertRaises(ValueError):
                    registar_movimento_stock(
                        produto_id=1,
                        tipo="ENTRADA",
                        quantidade=qtd_invalida,
                        utilizador_id=1,
                    )

        mock_obter_stock.assert_not_called()
        mock_atualizar_stock.assert_not_called()
        mock_registar_mov.assert_not_called()

    @patch("services.stock.registar_movimento_db")
    @patch("services.stock.atualizar_stock_produto_db")
    @patch("services.stock.obter_stock_atual_db")
    def test_tipo_invalido_lanca_erro(
        self, mock_obter_stock, mock_atualizar_stock, mock_registar_mov
    ):
        with self.assertRaises(ValueError):
            registar_movimento_stock(
                produto_id=1,
                tipo="AJUSTE",
                quantidade=2,
                utilizador_id=1,
            )

        mock_obter_stock.assert_not_called()
        mock_atualizar_stock.assert_not_called()
        mock_registar_mov.assert_not_called()

    @patch("services.stock.registar_movimento_db")
    @patch("services.stock.atualizar_stock_produto_db")
    @patch("services.stock.obter_stock_atual_db")
    def test_produto_inexistente_lanca_erro(
        self, mock_obter_stock, mock_atualizar_stock, mock_registar_mov
    ):
        mock_obter_stock.return_value = None

        with self.assertRaises(ValueError):
            registar_movimento_stock(
                produto_id=999,
                tipo="ENTRADA",
                quantidade=5,
                utilizador_id=1,
            )

        mock_atualizar_stock.assert_not_called()
        mock_registar_mov.assert_not_called()


class TestRegistoProduto(unittest.TestCase):

    @patch("services.stock.inserir_produto_db")
    @patch("services.stock.categoria_existe", return_value=True)
    def test_produto_valido_chama_inserir_produto_db(
        self, mock_categoria_existe, mock_inserir_produto
    ):
        registar_produto(
            codigo_sku="SKU-100",
            nome="Impressora",
            preco_unitario=12.5,
            categoria_id=1,
            stock_minimo=5,
            stock_atual=20,
        )

        mock_categoria_existe.assert_called_once_with(1)
        mock_inserir_produto.assert_called_once_with(
            "SKU-100", "Impressora", 12.5, 1, 5, 20
        )

    @patch("services.stock.inserir_produto_db")
    @patch("services.stock.categoria_existe", return_value=True)
    def test_sku_ou_nome_vazio_lanca_erro(
        self, mock_categoria_existe, mock_inserir_produto
    ):
        casos = [
            ("", "Impressora"),
            ("SKU-100", ""),
            (None, "Impressora"),
        ]

        for sku, nome in casos:
            with self.subTest(sku=sku, nome=nome):
                with self.assertRaises(ValueError):
                    registar_produto(sku, nome, 10.0, 1, 0, 0)

        mock_inserir_produto.assert_not_called()

    @patch("services.stock.inserir_produto_db")
    @patch("services.stock.categoria_existe", return_value=True)
    def test_preco_negativo_lanca_erro(
        self, mock_categoria_existe, mock_inserir_produto
    ):
        with self.assertRaises(ValueError):
            registar_produto("SKU-101", "Luvas", -1.0, 1, 0, 5)

        mock_inserir_produto.assert_not_called()

    @patch("services.stock.inserir_produto_db")
    @patch("services.stock.categoria_existe", return_value=True)
    def test_stock_negativo_lanca_erro(
        self, mock_categoria_existe, mock_inserir_produto
    ):
        for stock_min, stock_at in [(-1, 5), (2, -3)]:
            with self.subTest(stock_min=stock_min, stock_at=stock_at):
                with self.assertRaises(ValueError):
                    registar_produto("SKU-102", "Fita", 2.5, 1, stock_min, stock_at)

        mock_inserir_produto.assert_not_called()

    @patch("services.stock.inserir_produto_db")
    @patch("services.stock.categoria_existe", return_value=False)
    def test_categoria_inexistente_lanca_erro(
        self, mock_categoria_existe, mock_inserir_produto
    ):
        with self.assertRaises(ValueError):
            registar_produto("SKU-103", "Etiquetas", 4.0, 99, 2, 10)

        mock_categoria_existe.assert_called_once_with(99)
        mock_inserir_produto.assert_not_called()


if __name__ == "__main__":
    unittest.main()