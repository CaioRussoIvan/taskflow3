# 📝 Guia de Commits — TaskFlow

Use este arquivo como **referência** para criar os 10+ commits obrigatórios no GitHub.
Copie as mensagens na ordem abaixo ao subir os arquivos.

---

## ✅ Sequência de Commits Sugerida (mínimo 10)

```
1.  git commit -m "docs: add README with project description and scope"
2.  git commit -m "feat: add project structure with src, tests, docs directories"
3.  git commit -m "feat: implement TaskManager CRUD (create, read, update, delete)"
4.  git commit -m "feat: implement basic user authentication module"
5.  git commit -m "test: add unit tests for task creation and validation"
6.  git commit -m "test: add unit tests for authentication module"
7.  git commit -m "ci: configure GitHub Actions pipeline for automated testing"
8.  git commit -m "feat: add priority filter feature (scope change - Sprint 2)"
9.  git commit -m "feat: add daily report feature (scope change - Sprint 2)"
10. git commit -m "docs: update README with scope change justification"
11. git commit -m "test: add tests for priority filter and daily report"
12. git commit -m "fix: improve input validation for empty task titles"
```

---

## 📋 Cards do Kanban (GitHub Projects)

Crie um quadro com 3 colunas: **A Fazer | Em Progresso | Concluído**

### A Fazer (To Do)
- [ ] Revisar documentação final
- [ ] Criar diagrama UML de classes

### Em Progresso
- [ ] Configurar pipeline CI/CD
- [ ] Implementar testes automatizados

### Concluído (Done)
- [x] Configurar estrutura do repositório
- [x] Implementar CRUD de tarefas
- [x] Implementar autenticação de usuários
- [x] Criar README.md
- [x] Implementar filtro por prioridade (mudança de escopo)
- [x] Implementar relatório diário (mudança de escopo)

---

## 🔀 Instruções para Subir no GitHub

```bash
# 1. Crie o repositório no GitHub (público, sem README)
# 2. Clone e entre na pasta

git init
git remote add origin https://github.com/SEU-USUARIO/taskflow.git

# 3. Adicione os arquivos em grupos e faça commits separados
# Siga a ordem da sequência acima para ter histórico organizado

git add README.md
git commit -m "docs: add README with project description and scope"

git add src/task_manager.py
git commit -m "feat: implement TaskManager CRUD (create, read, update, delete)"

# ... e assim por diante

git push -u origin main
```
