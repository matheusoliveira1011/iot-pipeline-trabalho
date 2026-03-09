# Pipeline de Dados com IoT, Docker e PostgreSQL

## Descrição
Projeto acadêmico que cria um pipeline de dados usando:
- Python
- Docker
- PostgreSQL
- Streamlit

O sistema lê dados de temperatura de dispositivos IoT, armazena no banco de dados e exibe gráficos em um dashboard.

## Como rodar o projeto

### 1 - Instalar dependências
pip install -r requirements.txt

### 2 - Subir banco de dados
docker compose up -d

### 3 - Inserir dados no banco
python ingest_data.py

### 4 - Criar views SQL
Execute o arquivo:
create_views.sql

### 5 - Rodar o dashboard
streamlit run dashboard.py

## Dataset
Baixar no Kaggle:
Temperature Readings: IoT Devices

Coloque o CSV na pasta do projeto com o nome:
temperature_readings.csv