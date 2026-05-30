"""
task_manager.py
Módulo principal de gerenciamento de tarefas (CRUD).
TechFlow Solutions - Sistema TaskFlow
"""

import json
import os
from datetime import datetime


# Caminho do arquivo de dados (banco simples em JSON)
DATA_FILE = "tasks.json"


def _carregar_tarefas():
    """Carrega as tarefas do arquivo JSON. Retorna lista vazia se não existir."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _salvar_tarefas(tarefas):
    """Salva a lista de tarefas no arquivo JSON."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=2, ensure_ascii=False)


def criar_tarefa(titulo, descricao, prioridade="media"):
    """
    Cria uma nova tarefa.

    Args:
        titulo (str): Título da tarefa (obrigatório)
        descricao (str): Descrição detalhada
        prioridade (str): 'alta', 'media' ou 'baixa'

    Returns:
        dict: Tarefa criada com ID gerado automaticamente
    
    Raises:
        ValueError: Se título estiver vazio ou prioridade inválida
    """
    if not titulo or not titulo.strip():
        raise ValueError("O título da tarefa não pode ser vazio.")
    
    prioridades_validas = ["alta", "media", "baixa"]
    if prioridade not in prioridades_validas:
        raise ValueError(f"Prioridade inválida. Use: {prioridades_validas}")
    
    tarefas = _carregar_tarefas()
    
    # Gera ID incrementando o maior existente
    novo_id = max((t["id"] for t in tarefas), default=0) + 1
    
    nova_tarefa = {
        "id": novo_id,
        "titulo": titulo.strip(),
        "descricao": descricao.strip() if descricao else "",
        "prioridade": prioridade,
        "status": "pendente",  # pendente | em_progresso | concluido
        "criado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "atualizado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    
    tarefas.append(nova_tarefa)
    _salvar_tarefas(tarefas)
    
    print(f"✅ Tarefa #{novo_id} criada: {titulo}")
    return nova_tarefa


def listar_tarefas(filtro_prioridade=None, filtro_status=None):
    """
    Lista todas as tarefas, com filtros opcionais.

    Args:
        filtro_prioridade (str): Filtra por 'alta', 'media' ou 'baixa'
        filtro_status (str): Filtra por 'pendente', 'em_progresso' ou 'concluido'

    Returns:
        list: Lista de tarefas filtradas
    """
    tarefas = _carregar_tarefas()
    
    # Aplica filtro de prioridade (feature adicionada na mudança de escopo)
    if filtro_prioridade:
        tarefas = [t for t in tarefas if t["prioridade"] == filtro_prioridade]
    
    # Aplica filtro de status
    if filtro_status:
        tarefas = [t for t in tarefas if t["status"] == filtro_status]
    
    return tarefas


def buscar_tarefa(tarefa_id):
    """
    Busca uma tarefa pelo ID.

    Args:
        tarefa_id (int): ID da tarefa

    Returns:
        dict | None: Tarefa encontrada ou None
    """
    tarefas = _carregar_tarefas()
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            return tarefa
    return None


def atualizar_tarefa(tarefa_id, titulo=None, descricao=None, prioridade=None, status=None):
    """
    Atualiza campos de uma tarefa existente.

    Args:
        tarefa_id (int): ID da tarefa a atualizar
        titulo (str): Novo título (opcional)
        descricao (str): Nova descrição (opcional)
        prioridade (str): Nova prioridade (opcional)
        status (str): Novo status (opcional)

    Returns:
        dict: Tarefa atualizada

    Raises:
        ValueError: Se tarefa não encontrada ou dados inválidos
    """
    tarefas = _carregar_tarefas()
    
    tarefa = None
    indice = None
    for i, t in enumerate(tarefas):
        if t["id"] == tarefa_id:
            tarefa = t
            indice = i
            break
    
    if tarefa is None:
        raise ValueError(f"Tarefa #{tarefa_id} não encontrada.")
    
    # Atualiza apenas os campos fornecidos
    if titulo:
        if not titulo.strip():
            raise ValueError("Título não pode ser vazio.")
        tarefa["titulo"] = titulo.strip()
    
    if descricao is not None:
        tarefa["descricao"] = descricao.strip()
    
    if prioridade:
        if prioridade not in ["alta", "media", "baixa"]:
            raise ValueError("Prioridade inválida.")
        tarefa["prioridade"] = prioridade
    
    if status:
        if status not in ["pendente", "em_progresso", "concluido"]:
            raise ValueError("Status inválido.")
        tarefa["status"] = status
    
    tarefa["atualizado_em"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    tarefas[indice] = tarefa
    _salvar_tarefas(tarefas)
    
    print(f"✏️  Tarefa #{tarefa_id} atualizada.")
    return tarefa


def deletar_tarefa(tarefa_id):
    """
    Remove uma tarefa pelo ID.

    Args:
        tarefa_id (int): ID da tarefa a deletar

    Returns:
        bool: True se deletada com sucesso

    Raises:
        ValueError: Se tarefa não encontrada
    """
    tarefas = _carregar_tarefas()
    tarefas_filtradas = [t for t in tarefas if t["id"] != tarefa_id]
    
    if len(tarefas_filtradas) == len(tarefas):
        raise ValueError(f"Tarefa #{tarefa_id} não encontrada.")
    
    _salvar_tarefas(tarefas_filtradas)
    print(f"🗑️  Tarefa #{tarefa_id} deletada.")
    return True


def relatorio_diario():
    """
    Gera relatório de tarefas concluídas hoje.
    (Feature adicionada na mudança de escopo - Sprint 2)

    Returns:
        list: Tarefas concluídas na data atual
    """
    hoje = datetime.now().strftime("%Y-%m-%d")
    tarefas = _carregar_tarefas()
    
    concluidas_hoje = [
        t for t in tarefas
        if t["status"] == "concluido" and t["atualizado_em"].startswith(hoje)
    ]
    
    print(f"\n📊 Relatório do dia {hoje}: {len(concluidas_hoje)} tarefa(s) concluída(s)")
    return concluidas_hoje
