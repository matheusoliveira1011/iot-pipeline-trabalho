import pandas as pd
from sqlalchemy import create_engine

# caminho do dataset
CSV_FILE = "temperature_readings.csv"

# conexão com postgres
engine = create_engine("postgresql://postgres:postgres@localhost:5432/iot")

def main():
    df = pd.read_csv(CSV_FILE)

    # exemplo simples de limpeza
    df = df.dropna()

    # salvar no banco
    df.to_sql("temperature_readings", engine, if_exists="replace", index=False)

    print("Dados enviados para o PostgreSQL com sucesso!")

if __name__ == "__main__":
    main()