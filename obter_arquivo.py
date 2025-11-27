import pandas as pd
from collections import defaultdict

# Carrega a planilha Excel
df = pd.read_excel("DocSign_Todos.xlsx")

# Lista de setores conhecidos
setores = [
    "Setor Corporativo Administrativo",
    "Setor COT",
    "Setor Financeiro",
    "Setor Gestao de Contratos",
    "Setor RH"
]

# Dicionário para agrupar os IDs por setor
agrupados = defaultdict(list)

# Itera pelas linhas da planilha
for _, row in df.iterrows():
    setor = str(row.get("Responsabilidade", "")).strip()
    id_arquivo = row.get("Id Arquivo")

    # Converte o ID para string exata (evita arredondamento de float)
    if pd.notna(id_arquivo):
        id_str = str(int(id_arquivo))
    else:
        id_str = None

    if setor in setores:
        agrupados[setor].append(id_str)
    else:
        agrupados["Geral"].append(id_str)

# Descobre o tamanho máximo das listas
max_len = max(len(ids) for ids in agrupados.values())

# Preenche com None para igualar os comprimentos
for setor in agrupados:
    while len(agrupados[setor]) < max_len:
        agrupados[setor].append(None)

# Cria o DataFrame com colunas por setor
df_setores = pd.DataFrame(dict(agrupados))

# Salva em Excel
df_setores.to_excel("ids_por_setor.xlsx", index=False)

# Exibe o resultado
print(df_setores)