from pathlib import Path
from datetime import datetime
import shutil

#Nome do log onde serão locadas as informações de modificação e a pasta onde serão locados os arquivos adequadamente.
pasta_bunitinha = Path('arquivos_ajeitados')
arquivo_log = Path('registro.log')
arquivos_quantidade = 0
extensoes_encontradas = []

#percorre os arquivos, se a pasta da extensão não existir consequetemente ele a cria(lembre-se de colocar seus arquivos na pasta !organizador!.)
#Cria um log(se não existir um) e atualiza.
#is file verifica se é arquivo ou pasta
#.gitkeep para parar de apagar
for arquivo in Path('organizador').iterdir():
    if arquivo.is_file() and arquivo.name != '.gitkeep':

        arquivos_quantidade+=1
        extensao = arquivo.suffix[1:]
    #se não tiver extensao vai para sem_extensao
        if not extensao:
            subpasta = pasta_bunitinha / 'sem_extencao'
        else:
            if extensao not in extensoes_encontradas:
                extensoes_encontradas.append(extensao)
        
            subpasta = pasta_bunitinha / extensao
        
        if not subpasta.exists():
            subpasta.mkdir(exist_ok=True, parents=True)

        destino = subpasta/arquivo.name
        shutil.move(arquivo, destino)
#armazena as informações no log
        with open(arquivo_log, 'a', encoding='utf-8') as log:
            agora = datetime.now()
            log.write(agora.strftime(f'%d/%m/%Y %H:%M:%S movido o arquivo {arquivo.name} para a pasta {subpasta}\n'))

#terminal
print(f'{arquivos_quantidade} arquivos organizados com sucesso.')
print('extensões encontradas')
for extensao in extensoes_encontradas:
    print(extensao)