from pathlib import Path
from datetime import datetime
import shutil

pasta_bunitinha = Path('arquivos_ajeitados')
arquivo_log = Path('registro.log')
arquivos_quantidade = 0
extensoes_encontradas = []

for arquivo in Path('organizador').iterdir():
    arquivos_quantidade+=1
    extensao = arquivo.suffix[1:]
    if extensao not in extensoes_encontradas:
        extensoes_encontradas.append(extensao)

    subpasta = pasta_bunitinha/extensao
    if not subpasta.exists():
        subpasta.mkdir(exist_ok=True, parents=True)

    destino = subpasta/arquivo.name
    shutil.move(arquivo, destino)
    with open(arquivo_log, 'a', encoding='utf-8') as log:
        agora = datetime.now()
        log.write(agora.strftime(f'%d/%m/%Y %H:%M:%S movido o arquivo {arquivo.name} para a pasta {subpasta}\n'))

print(f'{arquivos_quantidade} arquivos organizados com sucesso.')
print('extensões encontradas')
for extensao in extensoes_encontradas:
    print(extensao)