# autor: Bruno Miranda
# Descrição: Faz o merge entre relatorio.parquet e relatorio_docs.parquet
#            usando "Grupo e Cota" <-> "Título" como chave de relacionamento.
#            Salva o resultado em V:\ProjetosED\data\etl-v-fat-doc-merge\relatorio_merged.parquet

import pandas as pd
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings_merge import PATH_FAT, PATH_DOCS, OUTPUT_DIR, OUTPUT_FILE


def extract() -> tuple[pd.DataFrame, pd.DataFrame]:
    print("Lendo relatorio.parquet...")
    df_fat = pd.read_parquet(PATH_FAT)
    print(f"  Linhas: {len(df_fat)}")

    print("Lendo relatorio_docs.parquet...")
    df_docs = pd.read_parquet(PATH_DOCS)
    print(f"  Linhas: {len(df_docs)}")

    return df_fat, df_docs


def transform(df_fat: pd.DataFrame, df_docs: pd.DataFrame) -> pd.DataFrame:
    # Garante que as chaves de join são string e sem espaços extras
    df_fat["Grupo e Cota"] = df_fat["Grupo e Cota"].astype(str).str.strip()
    df_docs["Título"]      = df_docs["Título"].astype(str).str.strip()

    print("\nFazendo merge...")
    df_merged = df_fat.merge(
        df_docs,
        how="inner",  # só quem tem documentação cadastrada
        left_on="Grupo e Cota",
        right_on="Título"
    )

    # Remove coluna "Título" duplicada (já temos "Grupo e Cota")
    df_merged.drop(columns=["Título"], inplace=True, errors="ignore")

    print(f"  Linhas após merge: {len(df_merged)}")
    print(" Apenas registros com documentação cadastrada foram mantidos.")

    return df_merged


def load(df: pd.DataFrame) -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_parquet(OUTPUT_FILE, index=False)
    print(f"\nSalvo em: {OUTPUT_FILE}")


def main():
    df_fat, df_docs = extract()
    df_merged = transform(df_fat, df_docs)
    load(df_merged)


if __name__ == "__main__":
    main()
