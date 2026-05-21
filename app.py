import json


def carregar_usuarios(caminho_arquivo):
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    return dados["usuarios"]


def filtrar_administradores(usuarios):
    return [
        usuario
        for usuario in usuarios
        if usuario["administrador"] == "true"
    ]


def ordenar_por_nome(usuarios):
    return sorted(
        usuarios,
        key=lambda usuario: usuario["nome"]
    )


def exibir_usuarios(usuarios):
    for usuario in usuarios:
        print(
            f'{usuario["nome"]} - {usuario["email"]}'
        )


def main():
    usuarios = carregar_usuarios("usuarios.json")

    admins = filtrar_administradores(usuarios)

    admins_ordenados = ordenar_por_nome(admins)

    exibir_usuarios(admins_ordenados)


if __name__ == "__main__":
    main()