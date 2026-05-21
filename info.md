### Passo 1: Definição e Arquitetura Inicial

* 
**O que fazer:** Escolher o tema e o objetivo do sistema.


* 
**Decisões críticas:** * Definir o tipo de interface: Console, Formulário (PyQt/CustomTkinter) ou Web (Flask/FastAPI).


* Escolher o SGBD (SQLite, MySQL ou PostgreSQL).




* 
**Ambiente:** Validar que o ambiente virtual `(venv)` está ativo e criar a estrutura inicial de pastas no VS Code.



### Passo 2: Modelagem e Persistência do Banco de Dados

* 
**O que fazer:** Criar o script/código para modelar e conectar ao banco de dados.


* 
**Requisitos a cumprir:** Criar pelo menos **3 tabelas** (ex: tabela de Usuários para o Login + 2 tabelas ligadas ao tema escolhido).


* 
**Meta:** Criar as funções em Python de `Insert`, `Update`, `Delete` e `Select` para interagir com essas tabelas.



### Passo 3: Criação das Interfaces Obrigatórias Base

* 
**O que fazer:** Codificar a estrutura visual e navegação básica das primeiras telas exigidas.


* 
**Requisitos a cumprir:** 1.  **Tela de Login:** Autenticar o usuário contra os dados cadastrados na tabela do banco de dados.
2.  **Tela Menu:** O painel principal que direcionará o usuário para as outras partes do sistema.
3.  **Tela Sobre:** Apresentar informações estáticas do projeto e matrículas dos integrantes.



### Passo 4: Desenvolvimento do "Coração" do Sistema (UIs do Tema)

* 
**O que fazer:** Desenvolver as telas onde o usuário gerencia as informações do tema escolhido.


* 
**Requisitos a cumprir:** Criar as interfaces restantes para atingir o mínimo de **10 UIs**.


* 
**Meta:** Vincular essas telas às operações de banco de dados (`Insert`, `Update`, `Delete`, `Select`) criadas no Passo 2.



### Passo 5: Funcionalidade de Exportação (JSON + ZIP)

* 
**O que fazer:** Programar o motor de backup do sistema.


* 
**Requisitos a cumprir:** Criar um botão/opção na interface que faça uma varredura nas tabelas do banco de dados, converta todas as informações em arquivos no formato **JSON** e, por fim, compacte esses arquivos gerando um arquivo **.zip**.



### Passo 6: Funcionalidade de Importação Web (Requests/URLlib)

* 
**O que fazer:** Programar a integração de dados externa.


* 
**Requisitos a cumprir:** Usar a biblioteca `requests` (ou `urllib`) para buscar dados disponibilizados em uma URL da web. O sistema deve processar essa resposta, salvar as informações em uma tabela específica do banco e exibi-las em uma UI dedicada dentro do programa.



### Passo 7: Testes Gerais, Ajustes e Preparação para Entrega

* **O que fazer:** Passar o "pente fino" no sistema.
* **Foco:** Tratar possíveis erros (ex: usuário digitar texto onde deveria ser número, falha de conexão na web) e gerar o arquivo `requirements.txt` para garantir que o projeto rode sem sustos no computador do professor durante a apresentação.
