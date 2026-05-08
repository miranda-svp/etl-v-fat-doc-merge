# etl-v-fat-doc-merge

ETL que faz o merge entre os dados de faturamento e documentação, gerando uma base unificada para a página web de validação de documentos.

---

## Estrutura do projeto

```
etl-v-fat-doc-merge/
├── config/
│   └── settings.py       # Configurações centralizadas (paths de input/output)
├── src/
│   └── etl_merge.py      # Script ETL principal
├── tests/                # Testes (a implementar)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Dependências dos projetos anteriores

Este projeto consome os outputs gerados por:
- **etl-v-fat-sheets** → `V:\ProjetosED\data\etl-v-fat-sheets\relatorio.parquet`
- **etl-v-doc-sheets** → `V:\ProjetosED\data\etl-v-doc-sheets\relatorio_docs.parquet`

Certifique-se de rodar os ETLs anteriores antes de executar este.

---

## Setup

### 1. Clone o repositório
```bash
git clone <url-do-repo>
cd etl-v-fat-doc-merge
```

### 2. Crie e ative a venv
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

---

## Rodando

```bash
python src/etl_merge.py
```

O arquivo será salvo em `V:\ProjetosED\data\etl-v-fat-doc-merge\relatorio_merged.parquet`.

---

## Output

| Campo | Valor |
|---|---|
| Arquivo | `relatorio_merged.parquet` |
| Tipo de join | `inner` — apenas registros com documentação cadastrada |
| Chave de relacionamento | `Grupo e Cota` ↔ `Título` |

---

## Dúvidas

Falar com **Bruno Miranda**.
