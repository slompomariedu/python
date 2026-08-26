import time
import random

def sorteio ():
    
    with open("frasesdigi.txt", "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()

    if linhas:
        fraseSorteada = random.choice(linhas)
        print(fraseSorteada.strip())
        return fraseSorteada.strip()
    else:
        print("O arquivo está vazio.")

print("Digite a frase abaixo o mais rápido possível: ")

fraseObjetivo = sorteio()

input("Pressione ENTER para começar...")

sec = time.time()

usuario = input("Digite aqui:")

sec2 = time.time()

print(" ========== RESULTADO ========== ")

tempoTotal = round((sec2 - sec),2)
print("Tempo total: ", tempoTotal)

velocidade = round((len(usuario) / tempoTotal) , 2)
print (f"Velocidade: {velocidade} caracteres por segundo")


if usuario == fraseObjetivo:
    print("Voce digitou corretamente!")
else:
    print("Voce digitou errado")


