"""
auth.py
Módulo de autenticação de usuários.
TechFlow Solutions - Sistema TaskFlow
"""

import hashlib
import json
import os


# Arquivo de usuários
USERS_FILE = "users.json"


def _hash_senha(senha):
    """Gera hash SHA-256 da senha para armazenamento seguro."""
    return hashlib.sha256(senha.encode()).hexdigest()


def _carregar_usuarios():
    """Carrega usuários do arquivo JSON."""
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _salvar_usuarios(usuarios):
    """Salva usuários no arquivo JSON."""
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=2)


def registrar_usuario(nome, senha):
    """
    Registra um novo usuário.

    Args:
        nome (str): Nome de usuário único
        senha (str): Senha com mínimo 4 caracteres

    Returns:
        bool: True se cadastrado com sucesso

    Raises:
        ValueError: Se nome já existe ou senha fraca
    """
    if not nome or not nome.strip():
        raise ValueError("Nome de usuário não pode ser vazio.")
    
    if len(senha) < 4:
        raise ValueError("Senha deve ter pelo menos 4 caracteres.")
    
    usuarios = _carregar_usuarios()
    
    if nome in usuarios:
        raise ValueError(f"Usuário '{nome}' já existe.")
    
    usuarios[nome] = {
        "senha_hash": _hash_senha(senha),
        "ativo": True
    }
    
    _salvar_usuarios(usuarios)
    print(f"👤 Usuário '{nome}' registrado com sucesso.")
    return True


def autenticar(nome, senha):
    """
    Autentica um usuário verificando nome e senha.

    Args:
        nome (str): Nome de usuário
        senha (str): Senha em texto puro

    Returns:
        bool: True se autenticado com sucesso
    """
    if not nome or not senha:
        return False
    
    usuarios = _carregar_usuarios()
    
    if nome not in usuarios:
        return False
    
    usuario = usuarios[nome]
    
    # Verifica se usuário está ativo e se a senha confere
    if usuario["ativo"] and usuario["senha_hash"] == _hash_senha(senha):
        print(f"🔓 Login realizado: {nome}")
        return True
    
    return False
