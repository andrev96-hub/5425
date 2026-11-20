from database.queries import verificar_utilizador_db

def autenticar_utilizador(username, password):
    if not username or not password:
        raise ValueError("O utilizador e a password não podem estar vazios.")
        
    utilizador = verificar_utilizador_db(username, password)
    
    if not utilizador:
        raise ValueError("Credenciais inválidas.")
        
    id_utilizador, db_username, perfil, ativo = utilizador
    
    if ativo == 0:
        raise ValueError("Esta conta encontra-se inativa. Contacte o gestor.")
        
    return {
        "id": id_utilizador,
        "username": db_username,
        "perfil": perfil
    }