"""
test_auth.py
Testes unitários para o módulo de autenticação.
"""

import os
import pytest

import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import src.auth as auth


@pytest.fixture(autouse=True)
def arquivo_temporario(tmp_path, monkeypatch):
    """Redireciona o arquivo de usuários para diretório temporário."""
    arquivo = tmp_path / "users.json"
    monkeypatch.setattr(auth, "USERS_FILE", str(arquivo))


class TestRegistrarUsuario:

    def test_registrar_usuario_valido(self):
        """Deve registrar usuário com dados válidos."""
        assert auth.registrar_usuario("joao", "senha123") is True

    def test_registrar_usuario_duplicado_levanta_erro(self):
        """Não deve permitir dois usuários com o mesmo nome."""
        auth.registrar_usuario("joao", "1234")
        with pytest.raises(ValueError, match="já existe"):
            auth.registrar_usuario("joao", "outrasenha")

    def test_registrar_senha_curta_levanta_erro(self):
        """Senha com menos de 4 caracteres deve levantar ValueError."""
        with pytest.raises(ValueError, match="4 caracteres"):
            auth.registrar_usuario("maria", "123")

    def test_registrar_nome_vazio_levanta_erro(self):
        """Nome vazio deve levantar ValueError."""
        with pytest.raises(ValueError):
            auth.registrar_usuario("", "senha123")


class TestAutenticar:

    def test_autenticacao_correta(self):
        """Deve autenticar com nome e senha corretos."""
        auth.registrar_usuario("admin", "1234")
        assert auth.autenticar("admin", "1234") is True

    def test_autenticacao_senha_errada(self):
        """Senha incorreta deve retornar False."""
        auth.registrar_usuario("admin", "1234")
        assert auth.autenticar("admin", "senhaerrada") is False

    def test_autenticacao_usuario_inexistente(self):
        """Usuário não cadastrado deve retornar False."""
        assert auth.autenticar("fantasma", "1234") is False

    def test_autenticacao_campos_vazios(self):
        """Campos vazios devem retornar False."""
        assert auth.autenticar("", "") is False
