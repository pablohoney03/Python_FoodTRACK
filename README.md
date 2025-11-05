# 🥗 FoodTrack

### Sistema de Controle de Estoque e Validade de Produtos

---

##  **Descrição do Projeto**

O **FoodTrack** é um sistema desenvolvido em **Python (Tkinter + SQLite)** com o objetivo de auxiliar na **gestão de produtos e ingredientes alimentícios**, permitindo o **controle de estoque**, **verificação de validade** e **alertas automáticos** sobre produtos próximos do vencimento ou com baixo estoque.

---

##  **Funcionalidades Principais**

*  Cadastro e gerenciamento de produtos e ingredientes.
*  Verificação automática de produtos próximos da validade (7 dias).
*  Alerta visual de baixo estoque com janela pop-up informativa.
*  Registro de preços de venda e compra, com formatação automática.
*  Sistema de login e cadastro de usuários.
*  Interface intuitiva com tabelas (Treeview) e destaques visuais.



---

## ⚙️ **Requisitos**

* Python 3.8 ou superior


---

## ▶️ **Como Executar o Projeto**

1. **Baixe ou clone o repositório:**

   ```bash
   git clone https://github.com/pablohoney03/Python_FoodTRACK.git
   cd FoodTrack
   ```
2. **Execute o script principal:**

   ```bash
   python main.py
   ```

3. **Usuário padrão**:

   ```
   Usuário: admin
   Senha: admin
   ```

---

## 🧠 **Funcionamento do Sistema**

###  `main.py`

Gerencia a **interface gráfica (Tkinter)** e as interações do usuário, incluindo:

* Login e cadastro de novos usuários.
* Abas de controle de estoque.
* Chamadas às funções do banco de dados (`db.py`).
* Exibição e atualização dinâmica da tabela de produtos.

###  `db.py`

Responsável por toda a camada de **persistência de dados (SQLite)**:

* Criação das tabelas `produtos` e `usuarios`.
* Inserção, atualização, exclusão e listagem de registros.
* Verificação de validade e estoque mínimo.
* Sistema de autenticação (login e registro).

###  `utils.py`

Contém **funções auxiliares** para manter o código principal mais limpo:

* Centralização da janela (`centralizar_janela`).
* Destacar temporariamente itens da tabela (`destacar_item`).
* Mostrar alertas automáticos (`mostrar_alertas`).
* Funções de formatação (datas, preços e quantidades).



## 🧰 **Limites de Estoque (padrões)**

| Unidade | Estoque Mínimo |
| ------- | -------------- |
| un      | 5              |
| kg      | 1              |
| g       | 500 g (0,5 kg) |
| l       | 2 L            |
| ml      | 500 ml (0,5 L) |

