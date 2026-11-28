# Sistema de Gestão de Stock e Rastreabilidade de Armazém

Aplicação web em **Python** e **Flask**, com base de dados **SQLite**, para o controlo de produtos, movimentos de stock e rastreabilidade de armazém.  
**Estado:** Funcional e testado.

## Resumo
Permite autenticar utilizadores com diferentes perfis, consultar e registar produtos, registar movimentos de `ENTRADA` e `SAIDA` de stock e consultar o histórico de movimentações.

## Highlights
- Autenticação de utilizadores com palavra-passe em hash SHA-256 e verificação de conta ativa.
- Dois perfis de acesso: **Gestor** e **Operador**, com controlo de rotas e permissões.
- Listagem e registo de novos produtos com validação de SKU, nome, valores não negativos e existência de categoria.
- Registo de movimentos de stock (`ENTRADA` e `SAIDA`) com validação de quantidades, bloqueio de stock negativo e gravação de `stock_anterior`, `stock_novo` e `utilizador_id`.
- Consulta do histórico de movimentos de stock.

## Overview
A aplicação centraliza o registo de produtos e o controlo das alterações de stock numa interface web com Flask e persistência em SQLite.
- **Operador (`operador1`):** acede à listagem de produtos (`/produtos`) e ao registo de novos produtos (`/produtos/novo`), ficando bloqueado nas rotas de movimento e histórico de stock.
- **Gestor (`admin`):** tem acesso à gestão de produtos, ao registo de movimentos de stock (`/stock/movimento`) e ao histórico completo (`/stock/historico`).
- **Regras de stock:** saídas superiores ao stock disponível são recusadas, quantidades devem ser números inteiros positivos e cada movimento atualiza o stock do produto e fica registado no histórico.

**Fora do âmbito:** Contabilidade e faturação, vendas diretas ao cliente final e gestão de recursos humanos.

## Arquitetura
O sistema está organizado em camadas:

| Camada | Função |
| :--- | :--- |
| **Apresentação** | Templates HTML renderizados pelo Flask (`templates/`) e interface (`UI/`) |
| **Rotas e Sessão** | Controlo de pedidos HTTP, autenticação e permissões por perfil em `app.py` |
| **Regras de Negócio** | Validação de produtos e movimentos de stock em `services/stock.py` |
| **Dados e Domínio** | Consultas e persistência em SQLite (`database/`), entidades (`models/`) e repositórios (`repositorio/`) |

**Modelo de dados:** entidades para utilizadores, categorias, produtos e movimentos de stock, ligadas por chaves estrangeiras na base de dados SQLite.

## Tecnologias
| Área | Tecnologia |
| :--- | :--- |
| **Backend Web** | Python 3, Flask |
| **Frontend** | HTML5, CSS |
| **Testes** | `unittest` (`tests/test_stock.py`) |
| **Dados e Ferramentas** | SQLite (`sqlite3`), ambiente virtual `venv`, Git e GitHub |

## Como Executar

1. Abrir o terminal na pasta do projeto:
   ```powershell
   cd "C:\Users\Nuki\Desktop\Projeto Final"

## Estrutura
Projeto Final/
├── database/
├── docs/
├── models/
├── repositorio/
├── services/
│   └── stock.py
├── templates/
│   ├── login.html
│   ├── produtos.html
│   ├── registar_produtos.html
│   ├── movimento_stock.html
│   └── historico_stock.html
├── tests/
│   └── test_stock.py
├── UI/
├── venv/
├── app.py
└── README.md