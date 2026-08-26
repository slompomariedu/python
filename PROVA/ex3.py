import numpy as np

python = np.array([101,102,103,104,105,106,107])
estatistica = np.array([103,104,108,109,110,105])
visualizacao = np.array([101,103,105,111,112])

pythonOuEstatistica = np.union1d(python, estatistica)
print("Python ou Estatistica: ", pythonOuEstatistica)

tresCursos = np.intersect1d(python, np.intersect1d(estatistica,visualizacao))
print("Nos tres cursos: ",tresCursos)

estatOuVisual = np.union1d(visualizacao, estatistica)
estatOuVisual_SemPython = np.setdiff1d(estatOuVisual, python)
print("Estatistica ou visualizacao, mas nao Python: ", estatOuVisual_SemPython)