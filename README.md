# 📋 TaskFlow - Sistema de Gerenciamento de Tarefas

> Projeto desenvolvido para a TechFlow Solutions | Disciplina de Engenharia de Software

---

## 🎯 Objetivo

Sistema web de gerenciamento de tarefas desenvolvido para uma startup de logística, permitindo acompanhar fluxo de trabalho em tempo real, priorizar tarefas críticas e monitorar o desempenho da equipe.

---

## 📐 Escopo Inicial

- CRUD completo de tarefas (criar, listar, atualizar, deletar)
- Sistema de prioridades (alta, média, baixa)
- Controle de status (pendente, em progresso, concluído)
- Autenticação básica de usuários

---

## 🔄 Metodologia Ágil

Utilizamos **Kanban** como metodologia principal, com quadro no GitHub Projects organizado em três colunas:

| A Fazer | Em Progresso | Concluído |
|---------|-------------|-----------|
| Backlog de tarefas | Itens em desenvolvimento | Funcionalidades entregues |

---

## 🛠️ Tecnologias

- **Linguagem:** Python 3.10+
- **Testes:** Pytest
- **CI/CD:** GitHub Actions
- **Banco de dados:** SQLite (via arquivo JSON para simplicidade)

---

## 🚀 Como Executar

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/taskflow.git
cd taskflow

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute o sistema
python src/main.py

# 4. Execute os testes
pytest tests/ -v
```

---

## 📁 Estrutura de Diretórios

```
taskflow/
├── src/
│   ├── main.py          # Ponto de entrada
│   ├── task_manager.py  # Lógica principal (CRUD)
│   └── auth.py          # Autenticação de usuários
├── tests/
│   ├── test_tasks.py    # Testes unitários de tarefas
│   └── test_auth.py     # Testes de autenticação
├── docs/
│   └── diagramas.md     # Documentação e diagramas
├── .github/
│   └── workflows/
│       └── ci.yml       # Pipeline de CI/CD
├── requirements.txt
└── README.md
```

---

## 🔀 Mudança de Escopo

**Data:** Sprint 2  
**Motivo:** O cliente solicitou, após a primeira revisão, a adição de um sistema de **filtro por prioridade** e **relatório de tarefas concluídas por dia**. Essa mudança foi incorporada ao backlog como nova feature, criando novos cards no Kanban e sendo implementada sem impactar as funcionalidades já entregues.

**Impacto:** Baixo — a arquitetura modular do sistema permitiu adicionar o filtro como método novo na classe `TaskManager`, sem refatoração do código existente.

---

## ✅ Testes Automatizados

Os testes cobrem:
- Criação de tarefas com dados válidos e inválidos
- Atualização e deleção de tarefas
- Filtro por prioridade (nova feature)
- Autenticação de usuários

Pipeline configurado via **GitHub Actions** para rodar automaticamente em todo `push` e `pull request`.

---

## 👨‍💻 Equipe

| Nome | Papel |
|------|-------|
| Desenvolvedor | Dev + Gestor de Projeto |

---

*TechFlow Solutions © 2025*
