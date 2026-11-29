[README.md](https://github.com/user-attachments/files/35584009/README.md)
# 🏨 Sistema de Gestão de Hotel

Aplicação de consola em **Python** para gerir um hotel: quartos, clientes, reservas e funcionários. Desenvolvida no âmbito da unidade curricular **Ambientes de Desenvolvimento Colaborativo** (Instituto Superior de Engenharia – Universidade do Algarve), como parte do **TP2 – Desenvolver a aplicação**.

---

## 📑 Índice

- [Sobre o projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Requisitos](#-requisitos)
- [Instalação e execução](#-instalação-e-execução)
- [Estrutura do projeto](#-estrutura-do-projeto)
- [Estruturas de dados](#-estruturas-de-dados)
- [Fluxo de trabalho com Git](#-fluxo-de-trabalho-com-git)
- [Documentação do código](#-documentação-do-código)
- [Melhorias futuras](#-melhorias-futuras)
- [Ajuda e contribuições](#-ajuda-e-contribuições)
- [Equipa](#-equipa)

---

## 💡 Sobre o projeto

**O que faz:** permite a um hotel registar e consultar, num único programa, os seus quartos, clientes, reservas e funcionários.

**Porque é útil:** centraliza a informação que normalmente fica dispersa (papel, folhas de cálculo) e evita erros como reservas esquecidas ou dados desatualizados. Por ser uma aplicação de consola sem dependências externas, é leve e fácil de executar em qualquer computador com Python.

---

## ✨ Funcionalidades

Todos os módulos implementam operações **CRUD** (Create, Read, Update, Delete) através de menus na consola.

| Módulo | Funcionalidades |
|---|---|
| **Quartos** | Listar inventário (ID, tipo, cama, estado), adicionar quarto, alterar estado (Disponível / Ocupado / Manutenção), consultar histórico de hóspedes, remover quarto |
| **Clientes** | Inserir, ver (todos, por nome ou por ID civil), editar e remover clientes |
| **Reservas** | Inserir (com cálculo automático da duração da estadia), ver ordenadas por data / nome / quarto, editar e remover reservas |
| **Funcionários** | Criar, ver, editar e eliminar funcionários, com escolha de função (Rececionista, Limpeza, Serviço de quartos, Cozinheiro, Empregado de mesa, Segurança, Manutenção) |

Os dados de clientes, reservas e funcionários são **persistidos em ficheiros JSON**.

---

## 🔧 Requisitos

- **Python 3.10 ou superior** (o código usa `match/case` e anotações do tipo `dict | None`)
- **Git** (Git Bash)
- Não são necessárias bibliotecas externas — apenas a biblioteca padrão (`json`, `os`, `datetime`).

> A aplicação funciona **apenas na consola de texto**, tal como exigido no enunciado (sem bibliotecas gráficas nem web).

---

## 🚀 Instalação e execução

1. **Clonar o repositório**

   ```bash
   git clone <URL_DO_REPOSITORIO>
   cd <NOME_DA_PASTA>
   ```

2. **Verificar a versão do Python**

   ```bash
   python --version
   ```

3. **Executar a aplicação**

   ```bash
   python main.py
   ```

4. Navegar pelo **Menu Principal**:

   ```
   ========== MENU PRINCIPAL ==========
   1 - Gestão de Quartos
   2 - Gestão de Clientes
   3 - Gestão de Reservas
   4 - Gestão de Funcionários
   5 - Sair
   ====================================
   ```

---

## 📁 Estrutura do projeto

```
.
├── main.py                  # Ponto de entrada e menu principal
├── quartos.py               # Gestão de quartos
├── clientes.py              # Gestão de clientes
├── reservas.py              # Gestão de reservas
├── Funcionarios.py          # Gestão de funcionários
├── lista_clientes.json      # Dados dos clientes
├── lista_reservas.json      # Dados das reservas
├── Dados_Funcionarios.json  # Dados dos funcionários
├── .gitignore
└── README.md
```

---

## 🗂️ Estruturas de dados

### Quartos (`quartos.py`)
Lista de dicionários mantida em memória:

```python
{
    "id": 101,
    "tipo": "Standard",
    "cama": "Casal",
    "estado": "Disponível",   # Disponível | Ocupado | Manutenção
    "historico": ["Ana Silva"]
}
```

### Clientes (`lista_clientes.json`)
Lista de listas: `[nome, id_civil, email, telemóvel]`

```json
["Coiso", "129387346", "a@e.i", "987654321"]
```

### Reservas (`lista_reservas.json`)
Lista de listas: `[nome, check_in, check_out, duração_dias, hora_chegada, tipo_quarto, quarto, preço, pedidos]`

```json
["Gajo", "23/01/2029", "30/01/2029", 7, "17:19", "Suite", "123", 879.0, "extra stuff"]
```

### Funcionários (`Dados_Funcionarios.json`)
Lista de listas: `[nome, idade, telemóvel, função, salário, horário]`

```json
["Trabalhador", 19, "192837465", "Rececionista", 500.0, "Manhã"]
```

---

## 🌿 Fluxo de trabalho com Git

O desenvolvimento seguiu um fluxo baseado em ramos, alojado no **GitHub** e trabalhado com **Git Bash** e **VS Code**.

- `main` — ramo estável, com a versão final de cada entrega
- `develop` — ramo de integração
- `feature/<nome>` — um ramo por funcionalidade/módulo (ex.: `feature/quartos`, `feature/clientes`)

**Boas práticas adotadas:**

- Commits frequentes e com mensagens descritivas
- Integração através de *Pull Requests* e *merges*
- Gestão de tarefas com *Issues*
- Vários elementos da equipa a contribuir com commits
- Documentação do projeto na **Wiki** do repositório

**Comandos úteis:**

```bash
git checkout -b feature/nova-funcionalidade   # criar ramo
git add .
git commit -m "Descrição da alteração"
git push -u origin feature/nova-funcionalidade
```

---

## 📝 Documentação do código

Todas as funções estão documentadas com *docstrings* que descrevem o seu objetivo, argumentos e valores devolvidos. Informação adicional (estruturas de dados, esquema da aplicação, políticas de ramos, *cheat-sheets*) encontra-se na **Wiki** do repositório.

---

## 🔮 Melhorias futuras

- Persistência dos quartos em ficheiro JSON
- Validação de datas e de entradas do utilizador
- Ligação entre reservas, clientes e quartos (verificação de disponibilidade)
- Cálculo automático do preço da reserva
- Relatórios (ocupação, receitas)
- Site de divulgação com Docusaurus (TP3)

---

## 🆘 Ajuda e contribuições

- **Dúvidas ou problemas:** abre uma *Issue* no repositório do GitHub ou contacta um dos elementos da equipa (ver abaixo).
- **Documentação adicional:** consulta a **Wiki** do repositório.
- **Contribuir:** cria um ramo `feature/...`, faz as alterações e abre um *Pull Request* para `develop`.

---

## 👥 Equipa

| Nome | Número | Contacto |
|---|---|---|
| Gabriel Azevedo | a94090 | a94090@ualg.pt |
| Tomás Afonso | a90471 | a90471@ualg.pt |
| Ricardo Bumbar | a94106 | a94106@ualg.pt |

**Docentes:** Pedro Guerreiro · Pedro Santos
**Unidade Curricular:** Ambientes de Desenvolvimento Colaborativo — ISE, Universidade do Algarve
