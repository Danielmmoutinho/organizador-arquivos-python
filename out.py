import os

cwd = os.getcwd()

lista_pastas = [i for i in os.listdir(cwd) if os.path.isdir(i)]

for pasta in lista_pastas:
    for i in os.listdir(pasta):
        path_origem = os.path.join(cwd,pasta,i)
        path_destino = os.path.join(cwd,i)
        os.rename(path_origem,path_destino)

    os.rmdir(pasta)
