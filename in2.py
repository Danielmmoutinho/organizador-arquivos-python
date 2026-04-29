import os

cwd = os.getcwd()

lista_completa = os.listdir(cwd)

lista_arquivos = [i for i in lista_completa if os.path.isfile(i) and '.py' not in i ] 

for i in lista_arquivos:
    nome_arquivo,tipo_arquivo = os.path.splitext(i)
    tipo_arquivo = tipo_arquivo.replace('.','')

    if not os.path.isdir(tipo_arquivo):
        os.mkdir(tipo_arquivo)

    path_origem = os.path.join(cwd,i)
    path_destino = os.path.join(cwd,tipo_arquivo,i)

    print(path_origem)
    print(path_destino)

    os.replace(path_origem,path_destino)




   