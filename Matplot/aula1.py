import os
os.system('cls')

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 

df = pd.read_csv('respiradores.csv')


#============================== BARRAS NA VERTICAL ==============================================

# x = df.MES
# altura = df.TOTAL
# plt.bar(x,altura,1.5,align = "center", edgecolor = "black", color = "pink")     #1.5 -> largura da barra           #align = "center" -> barra alinhada no centro
# plt.title("COMPRA DE RESPIRADORES POR MES")
# plt.xticks(rotation = 90)
# plt.yticks(rotation = 45)
# #plt.show()

# totalPorEstado = df.sum()[1:-1]
# print(totalPorEstado)

# x=df.columns[1:-1]     #da pimeira coluna(primeiro mês que aparece na tabela) até a penultima(ultima posição de algum mes)
# plt.bar(x,totalPorEstado, color = "orange", zorder = 2)     #zorder -> posição das camads. Nesse caso as barras estão na posição 1 enquanto as linhas do grip estão na posição 0 
# plt.title("COMPRA DE RESPIRADORES POR ESTADO")
# plt.xticks(rotation = 'vertical')
# plt.grid(zorder= 0)
# plt.show()


#============================== BARRAS NA HORIZONTAL ==============================================

# plt.barh(df.MES, df.TOTAL , color = "green")
# plt.title('COMPRA DE RESPIRADORES POR MÊS')
# plt.show()


#============================== GRAFICO DE LINHA =====================================================

# plt.plot(df.MES, df.PARANA , color = "green", marker = "x", linewidth = 8, markersize = 10)   #plot define como grafico de linha   #marker= "x" -> marca o ponto em especifico #markersize = 10 -> marcação estendida   #linewidth = 8 -> grossura da linha
# plt.xticks(rotation = 45)
# plt.grid(linestyle='dashed')              #grid com linhas pontilhadas
# plt. title("COMPRA DE RESPIRADORES POR MÊS NO PARANÁ")
# plt.show()


#============================== GRAFICO DE LINHA COM 3 ESTADOS=====================================================

# plt.plot(df.MES, df.PARANA , color = "blue", marker = "o", linewidth = 3, markersize = 5, label = "PARANA")
# plt.plot(df.MES, df["SÃO PAULO"] , color = "orange", marker = "o", linewidth = 3, markersize = 5, label = "SÃO PAULO")     #label -> define o nome que vai aparecer na legenda
# plt.plot(df.MES, df["SANTA CATARINA"] , color = "green", marker = "o", linewidth = 3, markersize = 5, label = "SANTA CATARINA")   
# plt.xticks(rotation = 45)
# plt.grid(linestyle='dashed')              #grid com linhas pontilhadas
# plt. title("COMPRA DE RESPIRADORES POR MÊS NO PARANÁ")
# plt.legend()            #printa a legend ado gráfico
# plt.show()


#============================== GRAFICO DE DISPERÇÃO =====================================================

# plt.scatter(df.MES, df.LIBANO , label = "Libano")
# plt.scatter(df.MES, df.PARANA , label = "Parana")
# plt.scatter(df.MES, df.AMAPA, label = 'Amapá')
# plt.legend()
# plt.title("")
# plt.xticks (rotation = 45)
# plt.show()


#============================== VARIOS GRAFICOS estilo matriz=====================================================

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



#============================== GRAFICOS PIZZA com porcentagem =====================================================

# estadosSul = df[['PARANA', 'SANTA CATARINA', 'RIO GRANDE DO SUL']]

# plt.pie(estadosSul.sum(), labels = estadosSul.columns, autopct = '%1.0f')

# plt.title('COMPRA DE RESPIRADORES NO SUL')
# plt.show()

#============================== GRAFICOS PIZZA com valores =====================================================

# estadosSul = df[['PARANA', 'SANTA CATARINA', 'RIO GRANDE DO SUL']]

# valores = estadosSul.sum()

# def valor(porcentagem):
#     total = valores.sum()
#     return int (porcentagem * total / 100)

# plt.pie(estadosSul.sum(), labels = estadosSul.columns, autopct = valor)

# plt.title('COMPRA DE RESPIRADORES NO SUL')
# plt.show()


#============================== GRAFICO DE BARRA COM DUAS BARRAS POR ITEM =====================================================

# plt.bar([a-0.25 for a in range(df.shape[0])],df.PARANA, width = 0.25,
#         label = 'Paraná', align = 'edge')
# plt.bar([a+0.25 for a in range(df.shape[0])],df.TOTAL/30,width = -0.25,
#        label = 'Média brasileira', align = 'edge')
# plt.xticks(np.arange(11),df.MES, rotation=45)
# plt.legend()
# plt.grid(color='lightgray',linestyle='dashed')

# ===================================== HISTOGRAMA ======================================
# Histogramas são gráficos de barras que apresentam a distribuição de uma variável dentro de um conjunto de dados.
# Vamos ver como se distribue o valor total de respiradores comprados em cada estado.

# totalPorEstado = df.iloc[:,1:-1].sum()
# print(totalPorEstado)

# plt.hist(totalPorEstado,ec='black',color='yellow')
# plt.show()

#============================== GRAFICO DE LINHA COM DUPLO EIXO Y =====================================================

fig, eixo = plt.subplots(ncols=1,nrows=1,figsize=(10,5))
eixo.plot(df.MES,df.PARANA,label='Paraná', color='darkblue')
 
eixo2 = eixo.twinx()
eixo2.plot(df.MES,df.TOTAL/30,color='red')
 
eixo2.tick_params(axis='y', labelcolor='red')
eixo.tick_params(axis='y', labelcolor='darkblue')
 
eixo.set_ylabel("Paraná", color='darkblue',fontsize=15)
eixo2.set_ylabel("Média brasileira", color='red',fontsize=15)
 
eixo.grid(color='lightblue')
eixo2.grid(color='pink')
 
eixo.set_title('Compra de respiradores PARANÁ X Média brasileira', fontsize= 15)

plt.show()


fig.savefig('grafico_parana.png')