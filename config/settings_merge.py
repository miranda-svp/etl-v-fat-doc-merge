import os

# ─── INPUTS ──────────────────────────────────────────────────
PATH_FAT  = r"V:\ProjetosED\data\etl-v-fat-sheets\relatorio.parquet"
PATH_DOCS = r"V:\ProjetosED\data\etl-v-doc-sheets\relatorio_docs.parquet"

# ─── OUTPUT ──────────────────────────────────────────────────
OUTPUT_DIR  = r"V:\ProjetosED\data\etl-v-fat-doc-merge"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "relatorio_merged.parquet")
