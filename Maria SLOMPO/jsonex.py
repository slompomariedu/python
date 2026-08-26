import json

with open("data.json", "r") as arquivo:
    dados = json.load(arquivo)

vendas = dados["vendas"]


print("Produtos vendidos:")
for venda in vendas:
    print("-", venda["produto"])


total_vendas = 0
for venda in vendas:
    total_vendas += venda["valor"]

print("\nTotal de vendas:", total_vendas)


total_por_produto = {}

for venda in vendas:
    produto = venda["produto"]
    valor = venda["valor"]

    if produto not in total_por_produto:
        total_por_produto[produto] = 0

    total_por_produto[produto] += valor


produto_mais_vendido = ""
maior_valor_produto = 0

for produto, valor in total_por_produto.items():
    if valor > maior_valor_produto:
        maior_valor_produto = valor
        produto_mais_vendido = produto

print("\nProduto mais vendido:", produto_mais_vendido)


total_por_vendedor = {}

for venda in vendas:
    vendedor = venda["vendedor"]
    valor = venda["valor"]

    if vendedor not in total_por_vendedor:
        total_por_vendedor[vendedor] = 0

    total_por_vendedor[vendedor] += valor


melhor_vendedor = ""
maior_valor_vendedor = 0

for vendedor, valor in total_por_vendedor.items():
    if valor > maior_valor_vendedor:
        maior_valor_vendedor = valor
        melhor_vendedor = vendedor

print("Melhor vendedor:", melhor_vendedor)


relatorio = {
    "total_vendas": total_vendas,
    "produto_mais_vendido": produto_mais_vendido,
    "melhor_vendedor": melhor_vendedor
}


with open("relatorio.json", "w") as arquivo:
    arquivo.write(json.dumps(relatorio))

print("\nRelatório gerado com sucesso!")
