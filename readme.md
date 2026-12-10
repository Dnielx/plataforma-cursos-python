<div align="center">

# 📚 Plataforma de Cursos — Gerenciador de Formações DSA (`CLI`)

**Script em Python para cadastrar, listar e remover formações e quantidades de cursos, validar opções e consultar dados por menu interativo no terminal.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-2EA44F?style=for-the-badge&logo=gnubash&logoColor=white)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-007EC6?style=for-the-badge)

</div>

---

## 📌 Sobre o Projeto

Script em Python (biblioteca padrão, terminal) que armazena formações da Data Science Academy e suas respectivas quantidades de cursos em um dicionário (`formacoes_dsa`), permitindo adicionar novos registros (`adicionar_curso`), excluir cursos cadastrados (`remover_curso`) e consultar o catálogo completo por meio de um menu interativo em loop contínuo (`while True`).

---

## ⚙️ Funcionalidades

| Recurso | Descrição |
| :--- | :--- |
| **➕ Adicionar Formação (`adicionar_curso`)** | Lê a quantidade de cursos (`int`) e o nome da formação, insere o par `chave: valor` no dicionário e confirma o cadastro. |
| **🗑️ Remover Formação (`remover_curso`)** | Exibe o dicionário atual, verifica com `in` se o curso informado existe e o remove com `del`, tratando nomes inexistentes. |
| **📋 Listar Formações (`ver cursos`)** | Percorre `formacoes_dsa.items()` com `for` e exibe cada formação acompanhada da sua quantidade de cursos. |
| **🛡️ Validação de Menu (`not in`)** | Bloqueia números ou opções inválidas no menu principal usando `not in` e `continue`, mantendo o fluxo estável. |
| **🚪 Encerramento (`sair`)** | Exibe mensagem de despedida e encerra o laço principal `while True` de forma limpa com `break`. |

---

## 🧠 Conceitos e Recursos da Linguagem

- **📖 Estrutura de Dados `dict` e `tuple`:** manipulação de pares `chave: valor` em `formacoes_dsa` (inserção, consulta e exclusão com `del`) e tupla de opções válidas no menu.
- **🧩 Funções (`def`) e Retorno (`return`):** operações de cadastro e remoção modularizadas em `adicionar_curso(dicionario)` e `remover_curso(dicionario)`.
- **🔄 Controle de Fluxo:** laço contínuo `while True`, iteração com `for chave, valor in ...items()`, condicionais `if`/`elif`/`else`, `continue` e `break`.
- **🧹 Tratamento de Entrada (`str` e `int`):** normalização de comandos com `.strip().lower()` e conversão numérica com `int(input(...))`.
- **🔍 Operadores de Associação e Formatação:** verificação de existência com `in` e `not in`, além de saída formatada com `print()` e f-strings (`f"..."`).

---

## 🚀 Como Executar

1. **Clone o repositório:**

```bash
git clone https://github.com/seu-usuario/gerenciador-formacoes-dsa.git
cd gerenciador-formacoes-dsa
```

2. **Execute o script no terminal:**

```bash
python plataforma_cursos.py
```

---

## 📝 Observações

- Os dados são armazenados **em memória** durante a execução do programa e retornam ao estado inicial ao reiniciar o script.
- Na opção `remover`, digite o nome da formação exatamente como exibido no catálogo (respeitando maiúsculas e acentuação).