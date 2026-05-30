"""
main.py
Ponto de entrada do sistema TaskFlow.
TechFlow Solutions - Sistema de Gerenciamento de Tarefas
"""

from src.task_manager import (
    criar_tarefa,
    listar_tarefas,
    atualizar_tarefa,
    deletar_tarefa,
    relatorio_diario,
)
from src.auth import registrar_usuario, autenticar


def demonstracao():
    """Demonstração do sistema com dados de exemplo."""
    print("=" * 50)
    print("   TASKFLOW - Sistema de Gerenciamento de Tarefas")
    print("=" * 50)

    # --- Autenticação ---
    print("\n🔐 Módulo de Autenticação")
    registrar_usuario("admin", "1234")
    sucesso = autenticar("admin", "1234")
    print(f"   Autenticação: {'✅ Sucesso' if sucesso else '❌ Falhou'}")

    # --- CRUD de Tarefas ---
    print("\n📋 Módulo de Tarefas (CRUD)")

    # Create
    t1 = criar_tarefa("Configurar banco de dados", "Instalar e configurar PostgreSQL", "alta")
    t2 = criar_tarefa("Criar tela de login", "Desenvolver UI de autenticação", "alta")
    t3 = criar_tarefa("Escrever documentação", "Documentar endpoints da API", "baixa")
    t4 = criar_tarefa("Revisar pull requests", "Code review do sprint", "media")

    # Read
    print("\n📄 Listando todas as tarefas:")
    for tarefa in listar_tarefas():
        print(f"   [{tarefa['id']}] {tarefa['titulo']} | {tarefa['prioridade'].upper()} | {tarefa['status']}")

    # Update
    atualizar_tarefa(t1["id"], status="em_progresso")
    atualizar_tarefa(t2["id"], status="concluido")

    # Filtro por prioridade (mudança de escopo)
    print("\n🔍 Tarefas de ALTA prioridade:")
    for tarefa in listar_tarefas(filtro_prioridade="alta"):
        print(f"   [{tarefa['id']}] {tarefa['titulo']} | {tarefa['status']}")

    # Relatório diário (mudança de escopo)
    relatorio_diario()

    # Delete
    deletar_tarefa(t3["id"])

    print("\n📄 Tarefas após deleção:")
    for tarefa in listar_tarefas():
        print(f"   [{tarefa['id']}] {tarefa['titulo']} | {tarefa['status']}")

    print("\n" + "=" * 50)
    print("   Demo finalizada com sucesso! ✅")
    print("=" * 50)


if __name__ == "__main__":
    demonstracao()
