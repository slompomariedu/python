import time

sec = time.time()
print(sec)
print(" ")
tempo = time.localtime(sec)
print(tempo)
print(" ")
print("Ano: ", tempo.tm_year)
print("Mes: ", tempo.tm_mon)
print("Dia: ", tempo.tm_mday)
print("Hora: ", tempo.tm_hour)
print("Minuto: ", tempo.tm_min)

resto = 365 - tempo.tm_yday 
print(f"Faltam {resto} dias para acabar o ano")


print(time.ctime())   #Mon Aug 24 13:11:31 2026

#CONTAGEM REGRESSIVA

for i in range(5,0,-1):
    print(i)
    time.sleep(1) #pausa de 1 segundo
print("GO!")