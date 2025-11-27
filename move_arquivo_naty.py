import os
import shutil

def mover_arquivo(origem, destino, nome_arquivo):
    try:
        origem_completo = os.path.join(origem, nome_arquivo)
        destino_completo = os.path.join(destino, nome_arquivo)
        shutil.move(origem_completo, destino_completo)
        return f"Movido: {nome_arquivo}"
    except Exception as e:
        return f"Erro ao mover {nome_arquivo}: {e}"

# Caminhos dos diretórios
origem = r"C:\Users\vitorgomes\Downloads"
destino = r"C:\Users\vitorgomes\Documents"

# Caminho do arquivo de log
caminho_log = "log_movimentos.txt"

# Garante que o diretório de destino existe
os.makedirs(destino, exist_ok=True)

# Lista arquivos da origem
arquivos_origem = os.listdir(origem)

maximo = 100  # número máximo de arquivos a mover
contador = 0

# Abre o arquivo de log
with open(caminho_log, "w", encoding="utf-8") as log:
    log.write("Log de movimentação de arquivos\n")
    log.write("=================================\n\n")
    

    for nome_arquivo in arquivos_origem:
        # Verifica se o arquivo tem extensão .tif ou .tiff
        if contador >= maximo:
            break

        if nome_arquivo.lower().endswith((".png", ".jpg")):
            origem_completo = os.path.join(origem, nome_arquivo)
            destino_completo = os.path.join(destino, nome_arquivo)

            resultado = mover_arquivo(origem, destino, nome_arquivo)

            log.write(f"{resultado}\n")
            log.write(f"Origem: {origem_completo}\n")
            log.write(f"Destino: {destino_completo}\n\n")

            contador += 1
