import json
arquivo = open('teste.json','r')

dados = arquivo.read()

arquivo.close()

dados = json.loads(dados)

print(dados['nome'])

print(type(dados))

dados['nome'] = 'Maria'

print(dados)

arquivo = open('teste.json','w')

arquivo.write(json.dumps(dados))