import numpy as np

vendedores = np.array([1,2,1,3,2,1,3,2,3,1])
regioes = np.array(["Norte","Sul","Norte","Sul","Leste","Norte","Leste","Sul","Sul","Leste"])
vendas = np.array([120,200,150,300,180,90,250,210,310,160])

print("\nTotal de vendas por vendedor:")
for v in np.unique(vendedores):
    total = np.sum(vendas[vendedores == v])
    print(f"Vendedor {v}: {total}")


print("\nTotal de vendas por regiao: ")
for r in np.unique(regioes):
    total = np.sum(vendas[regioes == r])
    print(f"Regiao {r}: {total}")



mediaGeral =np.mean(vendas)
vendasAcimaMedia = vendas[vendas > mediaGeral]
print ("Media geral de vendas: ", mediaGeral)
print("Vendas acima da media: ", vendasAcimaMedia)