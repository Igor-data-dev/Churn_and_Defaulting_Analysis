# 💳 Bank Data Generator – ETL de Inadimplência

> Um projeto completo de simulação e análise de inadimplência, desenvolvido em Python com integração ao MySQL e pipeline de ETL automatizado.  
> 

---

## 🧠 Sumário

1. [Visão Geral](#-visão-geral)
2. [Estrutura do Projeto](#-estrutura-do-projeto)
3. [Tecnologias Utilizadas](#-tecnologias-utilizadas)
4. [Instalação e Configuração](#️-instalação-e-configuração)
5. [Execução do Pipeline](#️-execução-do-pipeline)
6. [Modelagem dos Dados](#-modelagem-dos-dados)
7. [Fluxo ETL Completo](#️-fluxo-etl-completo)
8. [Extensões Futuras](#-extensões-futuras)
9. [Autor](#-autor)

---

## 💡 Visão Geral

Este projeto implementa um **pipeline ETL (Extract, Transform, Load)** que:
- Cria automaticamente um banco MySQL com tabelas dimensionais e fato;
- Gera dados falsos realistas (clientes, tempo, faturas e inadimplência);
- Insere todos os dados no banco;
- Prepara camadas `data/raw` e `data/processed` para análises futuras;
- Pode ser integrado a ferramentas como **Power BI**, **Metabase**, ou **Looker Studio**.

---

## 📂 Estrutura do Projeto
---

## 🧰 Tecnologias Utilizadas

| Categoria | Ferramenta / Biblioteca | Função |
|------------|--------------------------|---------|
| 🐍 Linguagem | **Python 3.10+** | Desenvolvimento principal |
| 🗄️ Banco de Dados | **MySQL 8+** | Armazenamento relacional |
| 📦 ORM | **SQLAlchemy + PyMySQL** | Conexão e manipulação SQL |
| 🎭 Geração de Dados | **Faker** | Dados falsos realistas |
| 📊 Análise | **Pandas, Numpy, Scipy** | Estatística e agregações |
| 📈 Visualização | **Matplotlib, Seaborn** | Gráficos e dashboards |
| 💾 ETL | **mysql-connector-python** | Inserção direta no banco |

---
## 💡 1️⃣ Visão Geral

Este projeto implementa um **pipeline ETL (Extract, Transform, Load)** que:
- Cria automaticamente um banco de dados MySQL com tabelas dimensionais e de fatos;
- Gera dados **realistas com Faker** (clientes, tempo e inadimplência);
- Insere os dados no banco de forma automatizada;
- Exporta dados limpos para `/data/raw` e `/data/processed`;
- Pode ser conectado a **Power BI**, **Metabase** ou **Looker Studio**.

---

## 📂 2️⃣ Estrutura do Projeto

```plaintext
📁 Nubank_ETL/
│
├── data/
│   ├── raw/                # Dados simulados antes da carga no banco
│   └── processed/          # Dados tratados e limpos após o ETL
│
├── scripts/
│   ├── 1_create_tables.py        # Cria tabelas no MySQL
│   ├── 2_generate_fake_data.py   # Gera dados falsos com Faker
│   ├── 3_insert_into_db.py       # Insere dados nas tabelas
│   ├── 4_build_pipeline.py       # Orquestra todas as etapas do ETL
│
├── requirements.txt
└── README.md

## 📂 4️⃣ Instalação e Configuração

## Instalação e Configuração

Siga os passos abaixo para configurar e rodar o projeto localmente.

### Pré-requisitos
- Python 3.12 ou superior
- MySQL 8 ou superior
- Git
- Pip (gerenciador de pacotes do Python)

### Passos de instalação e configuração
```bash
# 1. Clonar o repositório
git clone https://github.com/seu-usuario/bank-data-generator.git
cd bank-data-generator

# 2. Criar ambiente virtual
python -m venv venv

# 3. Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux / MacOS:
source venv/bin/activate

# 4. Instalar dependências
pip install -r requirements.txt

# 5. Configurar banco de dados MySQL
# - Crie um banco de dados chamado 'bank_data'
# - Atualize config.py com suas credenciais:
#     DB_HOST = 'localhost'
#     DB_USER = 'seu_usuario'
#     DB_PASSWORD = 'sua_senha'
#     DB_NAME = 'bank_data'
# - Execute script de criação de tabelas (opcional):
python scripts/create_tables.py

# 6. Rodar o projeto
python main.py

## 📂 5️⃣ Execução do Pipeline

## Descrição do Projeto

O **Bank Data Generator – ETL de Inadimplência** é um projeto profissional desenvolvido em Python, com integração ao MySQL, que simula e analisa dados de inadimplência de clientes bancários. O projeto foi estruturado como um pipeline de ETL completo, permitindo a geração de dados sintéticos realistas, transformação e carregamento automático no banco de dados, além de possibilitar análises estatísticas e criação de dashboards em ferramentas como Power BI.

O objetivo principal é fornecer um ambiente seguro e controlado para testar modelos de Machine Learning, realizar análises de risco de crédito e estudar padrões de inadimplência sem depender de dados reais sensíveis. Ele combina boas práticas de programação, automação de pipeline, uso de bibliotecas de manipulação de dados (como Pandas e NumPy) e integração com bancos relacionais, tornando-o adequado tanto para fins de aprendizado avançado quanto para demonstração em portfólio profissional.

## 📂 6️⃣ Modelagem de Dados

A seção de **Modelagem de Dados** descreve a estrutura das tabelas e relacionamentos utilizados no banco de dados do projeto. Aqui são definidos os principais elementos como clientes, transações, scores de crédito e histórico de inadimplência, garantindo consistência, integridade referencial e otimização para consultas analíticas. Esta modelagem é essencial para que o pipeline de ETL consiga carregar, transformar e consultar os dados de forma eficiente, permitindo análises precisas e relatórios confiáveis.

## 📂 7️⃣ Fluxo ETL Completo

O **Fluxo ETL Completo** detalha todas as etapas do pipeline do projeto, desde a geração dos dados sintéticos até a carga no banco de dados. O processo inclui: extração dos dados simulados, transformação aplicando regras de negócio, tratamento de inconsistências e outliers, normalização e enriquecimento de informações, e finalmente a carga no MySQL. Este fluxo garante que os dados estejam prontos para análises estatísticas, relatórios e visualizações, mantendo rastreabilidade e qualidade em cada etapa do pipeline.

## 📂 8️⃣ Extensões Futuras

A seção de **Extensões Futuras** descreve melhorias planejadas para o projeto, incluindo: integração com APIs externas de dados financeiros, aplicação de algoritmos de Machine Learning para previsão de inadimplência, criação de dashboards dinâmicos em Power BI ou outras ferramentas de BI, automatização de alertas sobre padrões críticos de inadimplência, e implementação de testes automatizados para validação do pipeline. Essas melhorias visam tornar o projeto mais robusto, escalável e útil para estudos avançados e aplicações reais.

## 📂 9️⃣ Autor

O projeto foi desenvolvido por **Igor Mendes**, profissional com formação em Física e experiência em análise de dados, Python, ETL e visualização de informações. O objetivo deste projeto é demonstrar habilidades em manipulação de grandes volumes de dados, integração com banco de dados MySQL, construção de pipelines automatizados e aplicação de boas práticas para projetos profissionais e portfólios técnicos.
