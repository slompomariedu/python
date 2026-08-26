import numpy as np


print("\n========== A ========== \n")
temperaturas = np.random.randint(18,41,(4,7))

print(temperaturas)

print("\n========== B ========== \n")

print(temperaturas.shape) 
print(temperaturas.ndim)
print(temperaturas.size)

print("\n========== C ========== \n")

print(temperaturas.reshape((1,28)))

temperaturasReshape = np.reshape(temperaturas, (7,4))
print(" ")
print(temperaturasReshape)

print("\n========== D ========== \n")

temperaturas_corrigidas = temperaturas + 1.5
print(temperaturas_corrigidas)

print("\n========== E ========== \n")

maquina1 = temperaturas_corrigidas[:1,:7]
maquina2 = temperaturas_corrigidas[1:2,:7]
maquina3 = temperaturas_corrigidas[2:3,:7]
maquina4 = temperaturas_corrigidas[3:4,:7]

print("Media de temperatura da maquina 1: ", round(maquina1.mean(),2))
print("Media de temperatura da maquina 2: ", round(maquina2.mean(),2))
print("Media de temperatura da maquina 3: ", round(maquina3.mean(),2))
print("Media de temperatura da maquina 4: ", round(maquina4.mean(),2))

dia1 = temperaturas_corrigidas[:4,:1]
dia2 = temperaturas_corrigidas[:4,1:2]
dia3 = temperaturas_corrigidas[:4,2:3]
dia4 = temperaturas_corrigidas[:4,3:4]
dia5 = temperaturas_corrigidas[:4,4:5]
dia6 = temperaturas_corrigidas[:4,5:6]
dia7 = temperaturas_corrigidas[:4,6:7]

print("\nMedia de temperatura no dia 1: ", round(dia1.mean(),2))
print("Media de temperatura no dia 2: ", round(dia2.mean(),2))
print("Media de temperatura no dia 3: ", round(dia3.mean(),2))
print("Media de temperatura no dia 4: ", round(dia4.mean(),2))
print("Media de temperatura no dia 5: ", round(dia5.mean(),2))
print("Media de temperatura no dia 6: ", round(dia6.mean(),2))
print("Media de temperatura no dia 7: ", round(dia7.mean(),2))

print("\n========== F ========== \n")

print("Temperaturas da maquina 2: ",maquina2)
print("Temperaturas registradas no dia 5:\n", dia5)
print("Temperaturas das maquinas 1 a 3 nos primeiros 4 dias: \n", temperaturas_corrigidas[:3,:4])

print("\n========== G ========== \n")

print("Temperaturas acima de 35 graus: ",temperaturas_corrigidas[temperaturas_corrigidas > 35 ])

print("\n========== H ========== \n")

tempMenos22 = temperaturas_corrigidas[temperaturas_corrigidas < 22 ]
print("Temperaturas abaixo de 22 graus: ",tempMenos22)

print("\n========== I ========== \n")

print("Media geral: ", round(temperaturas_corrigidas.mean(),2))
print("Valor maximo: ", temperaturas_corrigidas.max())
print("Valor minimo: ", temperaturas_corrigidas.min())
print("Desvio padrao: ", temperaturas_corrigidas.std())



