import os


#printa todas as pastas e files que tem no endereço que tenho aberto
print(os.listdir())


#serve para driar uma pasta dentro da pasta que já está operando
#os.mkdir("ImagensTeste")


#printa o endereço completo do arquivo
print(os.path.abspath(''))

#Retorna True se o arquivp existir nesse caminho
print(os.path.isfile("S:/COM/Human_Resources/01.Engineering_Tech_School/02.Internal/4 - Aprendizes/3 - Manufatura/3 - Manufatura 2025/3° Período/Alunos/Maria Eduarda Slompo/1- PYTHON/os/aula.py"))

#Retorna True se a pasta existir nesse caminho
print(os.path.isdir("S:/COM/Human_Resources/01.Engineering_Tech_School/02.Internal/4 - Aprendizes/3 - Manufatura/3 - Manufatura 2025/3° Período/Alunos/Maria Eduarda Slompo/1- PYTHON/os/ImagensTeste"))

novo_local=os.path.join("ImagensTeste","cc.jpg") #Juntar um ou mais arquivos em um caminho
os.rename("cc.jpg",novo_local) #O método Python rename () renomeia o arquivo ou diretório src para dst 