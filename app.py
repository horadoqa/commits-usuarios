from dataclasses import dataclass
from typing import List
import json


@dataclass
class Usuario:
    nome: str
    email: str
    password: str
    administrador: bool
    user_id: str


class UsuarioRepository:

    @staticmethod
    def carregar(caminho_arquivo: str) -> List[Usuario]:

        with open(
            caminho_arquivo,
            "r",
            encoding="utf-8"
        ) as arquivo:

            dados = json.load(arquivo)

        return [
            Usuario(
                nome=item["nome"],
                email=item["email"],
                password=item["password"],
                administrador=item["administrador"] == "true",
                user_id=item["_id"]
            )
            for item in dados["usuarios"]
        ]


class UsuarioService:

    @staticmethod
    def obter_administradores(
        usuarios: List[Usuario]
    ) -> List[Usuario]:

        return [
            usuario
            for usuario in usuarios
            if usuario.administrador
        ]

    @staticmethod
    def ordenar_por_nome(
        usuarios: List[Usuario]
    ) -> List[Usuario]:

        return sorted(
            usuarios,
            key=lambda usuario: usuario.nome
        )


class UsuarioView:

    @staticmethod
    def exibir(
        usuarios: List[Usuario]
    ) -> None:

        for usuario in usuarios:
            print(
                f"{usuario.nome} | "
                f"{usuario.email}"
            )


def main() -> None:

    usuarios = UsuarioRepository.carregar(
        "usuarios.json"
    )

    administradores = (
        UsuarioService.obter_administradores(
            usuarios
        )
    )

    administradores_ordenados = (
        UsuarioService.ordenar_por_nome(
            administradores
        )
    )

    UsuarioView.exibir(
        administradores_ordenados
    )


if __name__ == "__main__":
    main()