import json

arquivo = open("usuarios.json", "r", encoding="utf-8")

dados = json.load(arquivo)

arquivo.close()

usuarios = dados["usuarios"]

admins = []

for u in usuarios:
    if u["administrador"] == "true":
        admins.append(u)

admins.sort(key=lambda x: x["nome"])

for admin in admins:
    print(admin["nome"])