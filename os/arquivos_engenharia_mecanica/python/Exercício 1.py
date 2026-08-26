import os

# os.mkdir("PDF")
# os.mkdir("Imagens")
# os.mkdir("excel")
# os.mkdir("python")
# os.mkdir("stl")
# os.mkdir("txt")


def guardar(documento):
    tipo = documento.split(".")
    if len(tipo) ==2:
        if tipo[1] == "py":
            os.rename(documento, os.path.join("python", documento))
        if tipo[1] == "stl":
            os.rename(documento, os.path.join("stl", documento))
        if tipo[1] == "xlsx":
            os.rename(documento, os.path.join("excel", documento))
        if tipo[1] == "txt":
            os.rename(documento, os.path.join("txt", documento))
        if tipo[1] == "png":
            os.rename(documento, os.path.join("Imagens", documento))
        if tipo[1] == "pdf":
            os.rename(documento, os.path.join("PDF", documento))

for i in os.listdir():
    guardar(i)

