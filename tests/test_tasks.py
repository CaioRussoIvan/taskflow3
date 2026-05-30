"""
test_tasks.py
Testes unitários para o módulo de gerenciamento de tarefas.
Utiliza pytest + tmp_path para isolar arquivos de teste.
"""

import json
import os
import pytest

# Importa o módulo a ser testado
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import src.task_manager as tm


@pytest.fixture(autouse=True)
def arquivo_temporario(tmp_path, monkeypatch):
    """
    Fixture que redireciona o arquivo de dados para um diretório temporário,
    garantindo que cada teste começa com banco limpo.
    """
    arquivo = tmp_path / "tasks.json"
    monkeypatch.setattr(tm, "DATA_FILE", str(arquivo))


# ===================== TESTES DE CRIAÇÃO =====================

class TestCriarTarefa:

    def test_criar_tarefa_valida(self):
        """Deve criar tarefa com dados corretos."""
        tarefa = tm.criar_tarefa("Testar sistema", "Descrição de teste", "alta")
        assert tarefa["id"] == 1
        assert tarefa["titulo"] == "Testar sistema"
        assert tarefa["prioridade"] == "alta"
        assert tarefa["status"] == "pendente"

    def test_criar_multiplas_tarefas_ids_unicos(self):
        """IDs devem ser incrementais e únicos."""
        t1 = tm.criar_tarefa("Tarefa 1", "")
        t2 = tm.criar_tarefa("Tarefa 2", "")
        t3 = tm.criar_tarefa("Tarefa 3", "")
        assert t1["id"] == 1
        assert t2["id"] == 2
        assert t3["id"] == 3

    def test_criar_tarefa_titulo_vazio_levanta_erro(self):
        """Título vazio deve levantar ValueError."""
        with pytest.raises(ValueError, match="título"):
            tm.criar_tarefa("", "Descrição qualquer")

    def test_criar_tarefa_titulo_somente_espacos(self):
        """Título com só espaços deve levantar ValueError."""
        with pytest.raises(ValueError):
            tm.criar_tarefa("   ", "Descrição")

    def test_criar_tarefa_prioridade_invalida(self):
        """Prioridade inválida deve levantar ValueError."""
        with pytest.raises(ValueError, match="Prioridade"):
            tm.criar_tarefa("Tarefa", "Desc", "urgente")

    def test_criar_tarefa_prioridade_padrao_media(self):
        """Prioridade padrão deve ser 'media'."""
        tarefa = tm.criar_tarefa("Tarefa", "Desc")
        assert tarefa["prioridade"] == "media"


# ===================== TESTES DE LISTAGEM E FILTRO =====================

class TestListarTarefas:

    def test_listar_sem_tarefas_retorna_lista_vazia(self):
        """Sem tarefas criadas, deve retornar lista vazia."""
        assert tm.listar_tarefas() == []

    def test_listar_todas_as_tarefas(self):
        """Deve retornar todas as tarefas criadas."""
        tm.criar_tarefa("T1", "", "alta")
        tm.criar_tarefa("T2", "", "baixa")
        assert len(tm.listar_tarefas()) == 2

    def test_filtrar_por_prioridade_alta(self):
        """Filtro de prioridade deve retornar apenas tarefas corretas."""
        tm.criar_tarefa("Alta 1", "", "alta")
        tm.criar_tarefa("Baixa 1", "", "baixa")
        tm.criar_tarefa("Alta 2", "", "alta")
        resultado = tm.listar_tarefas(filtro_prioridade="alta")
        assert len(resultado) == 2
        assert all(t["prioridade"] == "alta" for t in resultado)

    def test_filtrar_por_status(self):
        """Filtro de status deve retornar apenas tarefas com o status correto."""
        t = tm.criar_tarefa("Tarefa", "", "media")
        tm.atualizar_tarefa(t["id"], status="concluido")
        tm.criar_tarefa("Outra", "", "media")  # status pendente
        
        concluidas = tm.listar_tarefas(filtro_status="concluido")
        assert len(concluidas) == 1
        assert concluidas[0]["status"] == "concluido"


# ===================== TESTES DE ATUALIZAÇÃO =====================

class TestAtualizarTarefa:

    def test_atualizar_status(self):
        """Deve atualizar o status corretamente."""
        tarefa = tm.criar_tarefa("Tarefa", "Desc")
        atualizada = tm.atualizar_tarefa(tarefa["id"], status="em_progresso")
        assert atualizada["status"] == "em_progresso"

    def test_atualizar_prioridade(self):
        """Deve atualizar a prioridade corretamente."""
        tarefa = tm.criar_tarefa("Tarefa", "Desc", "baixa")
        atualizada = tm.atualizar_tarefa(tarefa["id"], prioridade="alta")
        assert atualizada["prioridade"] == "alta"

    def test_atualizar_tarefa_inexistente_levanta_erro(self):
        """Atualizar ID inexistente deve levantar ValueError."""
        with pytest.raises(ValueError, match="não encontrada"):
            tm.atualizar_tarefa(999, status="concluido")

    def test_atualizar_status_invalido_levanta_erro(self):
        """Status inválido deve levantar ValueError."""
        tarefa = tm.criar_tarefa("Tarefa", "Desc")
        with pytest.raises(ValueError):
            tm.atualizar_tarefa(tarefa["id"], status="cancelado")


# ===================== TESTES DE DELEÇÃO =====================

class TestDeletarTarefa:

    def test_deletar_tarefa_existente(self):
        """Deve deletar a tarefa e reduzir a lista."""
        tarefa = tm.criar_tarefa("Para deletar", "")
        assert tm.deletar_tarefa(tarefa["id"]) is True
        assert tm.buscar_tarefa(tarefa["id"]) is None

    def test_deletar_tarefa_inexistente_levanta_erro(self):
        """Deletar ID inexistente deve levantar ValueError."""
        with pytest.raises(ValueError, match="não encontrada"):
            tm.deletar_tarefa(999)

    def test_deletar_nao_afeta_outras_tarefas(self):
        """Deletar uma tarefa não deve afetar as demais."""
        t1 = tm.criar_tarefa("Manter", "")
        t2 = tm.criar_tarefa("Deletar", "")
        tm.deletar_tarefa(t2["id"])
        assert tm.buscar_tarefa(t1["id"]) is not None
        assert len(tm.listar_tarefas()) == 1
