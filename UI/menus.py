import sys
import os

# Garante que a raiz do projeto está no path para importar os serviços
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.auth import autenticar_utilizador

def menu_login():
    print("\n" + "="*40)
    print("   SISTEMA DE ARMAZÉM - LOGIN")
    print("="*40)
    username = input("Utilizador: ").strip()
    password = input("Password: ").strip()
    
    try:
        utilizador = autenticar_utilizador(username, password)
        print(f"\n[SUCESSO] Bem-vindo, {utilizador['username']}! Perfil: {utilizador['perfil'].upper()}")
        return utilizador
    except ValueError as e:
        print(f"\n[ERRO] {e}")
        return None

def menu_gestor():
    while True:
        print("\n" + "-"*30)
        print("       MENU GESTOR")
        print("-"*30)
        print("1. Registar Produto")
        print("2. Listar Produtos")
        print("3. Gestão de Utilizadores")
        print("0. Terminar Sessão")
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == "1":
            print("\n> [Funcionalidade de Registo de Produto a integrar aqui]")
        elif opcao == "2":
            print("\n> [Funcionalidade de Listagem a integrar aqui]")
        elif opcao == "3":
            print("\n> [Funcionalidade de Gestão de Utilizadores a integrar aqui]")
        elif opcao == "0":
            print("\nA terminar sessão de gestor...")
            break
        else:
            print("\n[AVISO] Opção inválida! Tente novamente.")

def menu_operador():
    while True:
        print("\n" + "-"*30)
        print("      MENU OPERADOR")
        print("-"*30)
        print("1. Listar Produtos")
        print("2. Registar Entrada de Stock")
        print("3. Registar Saída de Stock")
        print("0. Terminar Sessão")
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == "1":
            print("\n> [Funcionalidade de Listagem a integrar aqui]")
        elif opcao == "2":
            print("\n> [Funcionalidade de Entrada de Stock a integrar aqui]")
        elif opcao == "3":
            print("\n> [Funcionalidade de Saída de Stock a integrar aqui]")
        elif opcao == "0":
            print("\nA terminar sessão de operador...")
            break
        else:
            print("\n[AVISO] Opção inválida! Tente novamente.")

def iniciar_aplicacao():
    while True:
        utilizador = menu_login()
        
        if utilizador:
            # Controlo de Acesso por Perfil (RF02)
            if utilizador["perfil"] == "gestor":
                menu_gestor()
            elif utilizador["perfil"] == "operador":
                menu_operador()
        
        sair = input("\nDeseja sair completamente da aplicação? (s/n): ").strip().lower()
        if sair == 's':
            print("\nObrigado por utilizar o sistema de armazém.")
            break

if __name__ == "__main__":
    iniciar_aplicacao()