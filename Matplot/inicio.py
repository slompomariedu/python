import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv('matplot/respiradores.csv')

#1
# x=df.MES  
# altura=df.TOTAL
# plt.bar(x,altura,1.5,align = "center", edgecolor="black")# o x define onde cada barra aparece no eixo horizontal; a altura define a altura de cada barra; 1.5 é a largura da barra, align centraliza a barra no valor do eixo x; edge coloca borda preta nas barras
# plt.title("COMPRA DE RESPIRADORES POR MÊS")
# plt.xticks(rotation = 90)#rotaciona em 90 graus os nomes do eixo x
# plt.yticks(rotation = 45)#rotaciona em 45 graus os nomes do eixo y
# plt.show()#mostra o grafico na tela


#2
# total_por_estado = df.sum()[1:-1]
# x = df.columns[1:-1]
# plt.bar(x, total_por_estado, color = 'black', zorder=3)#grafico de barras verticais
# plt.title('COMPRA DE RESPIRADORES POR ESTADO')
# plt.xticks(rotation = 'vertical')
# plt.grid(zorder=0)
# plt.show()

#3

# plt.barh(df.MES,df.TOTAL, color = 'purple')#grafico de barras horizontal
# plt.title("COMPRA DE RESPIRADORES POR MES")
# plt.show()

#4

# plt.plot(df.MES,df.PARANA, color = 'purple',  marker = 'x', linewidth = 2, markersize = 15)#grafico de linhas
# plt.xticks(rotation= 45)
# plt.grid(linestyle = 'solid')#'-', '--', '-.', ':', 'None', ' ', '', 'solid', 'dashed', 'dashdot', 'dotted'
# plt.title("COMPRA DE RESPIRADORES POR MÊS NO PARANÁ")
# plt.show()

#5exercicio
# plt.plot(df.MES, df.PARANA, color = 'blue', marker = 'o', linewidth = 2, markersize = 10, label="Paraná")
# plt.plot(df.MES, df['SÃO PAULO'], color = 'orange', marker = 'o', linewidth = 2, markersize = 10, label="São Paulo")
# plt.plot(df.MES, df['SANTA CATARINA'], color = 'green', marker = 'o', linewidth = 2, markersize = 10, label="Santa Catarina")
# plt.grid(linestyle = 'dashed')
# plt.xticks(rotation= 45)
# plt.title("EXEMPLO")
# plt.legend(loc="upper right")
# plt.show()

#6

# plt.scatter(df['MES'], df['PERNAMBUCO'], label = 'Pernambuco')
# plt.scatter(df['MES'],df['AMAPA'], label = 'Amapá')
# plt.scatter(df['MES'],df['PARANA'], label = 'Paraná')
# plt.scatter(df['MES'],df['SANTA CATARINA'], label = 'Santa Catarina')
# plt.scatter(df['MES'],df['GOIAS'], label = 'Goiás')
# plt.legend()
# plt.title("")
# plt.xticks(rotation=45)
# plt.legend()
# plt.show()

#7 matriz(varios graficos)

# fig, eixo = plt.subplots(nrows = 2, ncols = 2, figsize = (20,20))
# eixo[0][0].bar(df.MES,df.TOTAL)
# eixo[0][1].bar(df.columns[1:-1],df.sum()[1:-1])
# eixo[1][0].scatter(df['MES'],df['GOIAS'], label = 'Goiás')
# eixo[1][1].plot(df.MES,df.PARANA, color = 'purple', marker='x', linewidth = 3, markersize=10)
# eixo[0][0].set_title("Oi")
# eixo[0][0].set_ylabel("Ola")
# eixo[0][0].tick_params(axis='x',  labelrotation=45) # os métodos dos eixos de subplots são diferentes das funções do plot
# eixo[0][1].tick_params(axis='x', labelrotation=90)
# eixo[1][0].tick_params(axis='x', labelrotation=45) # os métodos dos eixos de subplots são diferentes das funções do plot
# eixo[1][1].tick_params(axis='x', labelrotation=90)

# plt.show()

#8 (pizza)

# estados_sul = df[['PARANA', 'SANTA CATARINA', 'RIO GRANDE DO SUL ', 'ESPIRITO SANTO ']]

# plt.pie(estados_sul.sum(), labels=estados_sul.columns, autopct='%1.0f')

# plt.title('COMPRA DE RESPIRADORES NO SUL')
# plt.show()

#9 FUNÇAO(pizza)

# estados_sul = df[['PARANA', 'SANTA CATARINA', 'RIO GRANDE DO SUL ', 'ESPIRITO SANTO ']]

# valores = estados_sul.sum()

# def valor(porcentagem):
#     total = valores.sum()
#     return int(porcentagem * total / 100)

# plt.pie(valores, labels=estados_sul.columns, autopct=valor)

# plt.title('COMPRA DE RESPIRADORES NO SUL')
# plt.show()

#10 grafico de barras duplo

# print(df.shape)
# print([a-0.25 for a in range(df.shape[0])])
# print([a+0.25 for a in range(df.shape[0])])
# print(df.PARANA)
    
# plt.bar([i-0.25 for i in range(df.shape[0])],df.PARANA, width = +0.25,
#         label = 'Paraná', align = 'edge')
 
# plt.bar([a+0.25 for a in range(df.shape[0])],df.TOTAL/30,width = -0.25,
#        label = 'Média brasileira', align = 'edge')
# plt.legend()
# plt.grid(color='lightgray',linestyle='dashed')

# plt.show()

#11


# plt.bar([a-0.25 for a in range(df.shape[0])],df.PARANA, width = 0.25,
#         label = 'Paraná', align = 'edge')
# plt.bar([a+0.25 for a in range(df.shape[0])],df.TOTAL/30,width = -0.25,
#        label = 'Média brasileira', align = 'edge')
# plt.xticks(np.arange(11),df.MES, rotation=45)
# plt.legend()
# plt.grid(color='lightgray',linestyle='dashed')
# plt.show()

#12

# total_por_estado = df.iloc[:,1:,-1].sum()

# plt.hist(total_por_estado,ec='black',color='yellow')
# plt.show()

#13

# fig, eixo = plt.subplots(ncols=1,nrows=1,figsize=(10,5))
# eixo.plot(df.MES,df.PARANA,label='Paraná', color='darkblue')
 
# eixo2 = eixo.twinx()
# eixo2.plot(df.MES,df.TOTAL/30,color='red')
 
# eixo2.tick_params(axis='y', labelcolor='red')
# eixo.tick_params(axis='y', labelcolor='darkblue')
 
# eixo.set_ylabel("Paraná", color='darkblue',fontsize=15)
# eixo2.set_ylabel("Média brasileira", color='red',fontsize=15)
 
# eixo.grid(color='lightblue')
# eixo2.grid(color='pink')
 
# eixo.set_title('Compra de respiradores PARANÁ X Média brasileira', fontsize= 15)

# plt.show()

#14 exercicio

norte = ["ACRE", "AMAPA", "AMAZONAS", "PARA", "RONDONIA", "RORAIMA", "TOCANTINS"]

nordeste = ["MARANHÃO", "PIAUI", "RIO GRANDE DO NORTE", "CEARA", "PARAIBA", "BAHIA", "PERNAMBUCO", "ALAGOAS", "SERGIPE"]

centro_oeste = ["GOIAS", "MATO GROSSO", "MATO GROSSO DO SUL", "DISTRITO FEDERAL"]

sudeste = ["MINAS GERAIS", "ESPIRITO SANTO", "RIO DE JANEIRO", "SÃO PAULO"]

sul = ["PARANA", "SANTA CATARINA", "RIO GRANDE DO SUL"]


df["Norte"] = df[norte].sum(axis=1)
df["Nordeste"] = df[nordeste].sum(axis=1)
df["Centro-Oeste"] = df[centro_oeste].sum(axis=1)
df["Sudeste"] = df[sudeste].sum(axis=1)
df["Sul"] = df[sul].sum(axis=1)


plt.plot(df["MES"], df["Norte"], label="Norte")
plt.plot(df["MES"], df["Nordeste"],  label="Nordeste")
plt.plot(df["MES"], df["Centro-Oeste"],  label="Centro-Oeste")
plt.plot(df["MES"], df["Sudeste"], label="Sudeste")
plt.plot(df["MES"], df["Sul"],  label="Sul")

plt.title("Compra de respiradores por região")
plt.xlabel("Meses")
plt.ylabel("Quantidade de respiradores")
plt.xticks(rotation=45)
plt.grid(linestyle="dashed", color="lightgray")
plt.legend()
plt.show()










