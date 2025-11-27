import os
import shutil
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
import os, shutil


def copiar_arquivo(origem, destino, nome_arquivo):
    try:
        origem_completo = os.path.join(origem, nome_arquivo)
        destino_completo = os.path.join(destino, nome_arquivo)
        shutil.copy2(origem_completo, destino_completo)
        return f"Copiado: {nome_arquivo}"
    except Exception as e:
        return f"Erro ao copiar {nome_arquivo}: {e}"


# Caminhos dos diretórios
origem = r"C:\Users\vitorgomes\Patrus Transportes Urgentes Ltda\Rogerio Oliveira (GER SISTEMAS MTZ) - Docusign"
destino = r"\\docsignhistori.file.core.windows.net\docsignhistorico\Docusign_COT"

# Caminho da planilha com os IDs
caminho_planilha = "cot.xlsx"

# Caminho do arquivo de log
caminho_log = "log_copias_cot.txt"

# Lê a planilha
df_ids = pd.read_excel(caminho_planilha)

# Extrai todos os IDs em uma única lista, ignorando NaNs
ids_procurados = pd.unique(df_ids.values.ravel())
ids_procurados = [str(int(id)) for id in ids_procurados if pd.notna(id)]

# Garante que o diretório de destino existe
os.makedirs(destino, exist_ok=True)

arquivos_origem = os.listdir(origem)

# Abre o arquivo de log
with open(caminho_log, "w", encoding="utf-8") as log:
    log.write("Log de cópias de arquivos por ID\n")
    log.write("=================================\n\n")
    # Itera pelos IDs e procura arquivos que os contenham
    for id_arquivo in ids_procurados:
        for nome_arquivo in arquivos_origem:
            if nome_arquivo.startswith(f"{id_arquivo}_"):
                origem_completo = os.path.join(origem, nome_arquivo)
                destino_completo = os.path.join(destino, nome_arquivo)

                try:
                    copiar_arquivo(origem, destino,nome_arquivo)
                    log.write(f"Copiado: {nome_arquivo}\n")
                    log.write(f"Origem: {origem_completo}\n")
                    log.write(f"Destino: {destino_completo}\n\n")
                except Exception as e:
                    log.write(f"Erro ao copiar {nome_arquivo}: {e}\n\n")

                