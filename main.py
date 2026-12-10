#imports
from pathlib import Path
from datetime import datetime
import shutil

#variaveis
pasta_bunitinha = Path('arquivos_ajeitados')
arquivo_log = Path('registro.log')
arquivos_quantidade = 0
extensoes_encontradas = []

#funções
def registrar_log(arquivo_log, arquivo, subpasta):
    with open(arquivo_log, 'a', encoding='utf-8') as log:
        agora = datetime.now()
        log.write(agora.strftime(f'%d/%m/%Y %H:%M:%S movido o arquivo {arquivo.name} para a pasta {subpasta}\n'))

def organizar_arquivos():
    global arquivos_quantidade
    for arquivo in Path('organizador').iterdir():
        if arquivo.is_file() and arquivo.name != '.gitkeep':

            extensao = arquivo.suffix[1:]
    #se não tiver extensao vai para sem_extensao
            if not extensao:
                subpasta = pasta_bunitinha / 'sem_extensao'
            else:
                if extensao not in extensoes_encontradas:
                    extensoes_encontradas.append(extensao)
        
                subpasta = pasta_bunitinha / extensao
        
            if not subpasta.exists():
                subpasta.mkdir(exist_ok=True, parents=True)

            destino = subpasta/arquivo.name
        
            if not destino.exists():
                shutil.move(arquivo, destino)
                arquivos_quantidade+=1
                registrar_log(arquivo_log, arquivo, subpasta)
        #arquivo ja existe e o seu novo sera renomeado
            else:
                nome = arquivo.stem
                extensao = arquivo.suffix
                contador = 1

                novo_nome = f'{nome}_{contador}{extensao}'
                novo_destino = subpasta / novo_nome

                while novo_destino.exists():
                    contador += 1
                    novo_nome = f'{nome}_{contador}{extensao}'
                    novo_destino = subpasta / novo_nome

                shutil.move(arquivo, novo_destino)
                arquivos_quantidade += 1
                registrar_log(arquivo_log, novo_nome, subpasta)

def mostrar_terminal():
    print(f'{arquivos_quantidade} arquivos organizados com sucesso.')
    print('extensões encontradas')
    for extensao in extensoes_encontradas:
        print(extensao)

#puxar funções
organizar_arquivos()
mostrar_terminal()

