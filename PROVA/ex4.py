import pandas as pd

alunos = pd.read_csv("alunos.csv", sep=",")

mais10Faltas = alunos[alunos["faltas"] > 10]

print("\n========= ALUNOS COM MAIS DE 10 FALTAS =========\n",mais10Faltas)

alunosCieComp = alunos[alunos["curso"] == "Ciência da Computação"]

print("\n======= ALUNOS DE CIENCIA DA COMPUTACAO =======\n",alunosCieComp)


cieComp5faltas = alunos[(alunos["curso"] == "Ciência da Computação") & (alunos["faltas"] < 5)]

print("\n======= ALUNOS DE CIENCIA DA COMPUTACAO COM MENOS DE 5 FALTAS =======\n",cieComp5faltas)

print("\n========== D ========== \n")

alunos["cidade"] = alunos["cidade"].fillna("Nao informado")


print("\n========== E ========== \n")

alunos["nota_prova2"] = alunos["nota_prova2"].fillna(alunos["nota_prova2"].mean())

print("\n========== F ========== \n")

def media_Notas(linha):
    return ((linha["nota_prova1"] + linha["nota_prova2"])/2)

mediaNotas = alunos.apply(media_Notas, axis=1)
alunos["Media Notas"] = mediaNotas
print(alunos.columns)

print("\n========== G ========== \n")

def situacao (linha):
    if (linha["Media Notas"] >= 6):
        return "Aprovado"
    else:
        return "Reprovado"

situacaoAluno = alunos.apply(situacao, axis=1)
alunos["Situacao Aluno"] = situacaoAluno
print(alunos.columns)

print("\n========== H ========== \n")

colunasSelecionadas = ["nome", "curso", "Situacao Aluno"]
print(alunos[colunasSelecionadas])

