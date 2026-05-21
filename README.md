# Commits Usuários

Uma “linha evolutiva” no Git: o mesmo problema sendo resolvido em níveis diferentes de maturidade técnica.

Fica excelente para mostrar evolução técnica no Git.

Perfeito — mas esse conteúdo é JSON, não CSV.
Então o ideal é usar um arquivo externo chamado:

```text
usuarios.json
```

Isso melhora ainda mais o exemplo porque:

* Júnior normalmente lê JSON “na mão”
* Pleno organiza parsing
* Sênior modela domínio e valida dados

Fica excelente para mostrar evolução técnica no Git.

---

# Estrutura do projeto

```text
projeto/
├── usuarios.json
├── app.py
├── requirements.txt
└── README.md
```

---

# usuarios.json

Arquivo com informações dos usuários.

---

# Commit 1 — Estilo Júnior

## Características

* Tudo em um arquivo
* Sem funções
* Sem tratamento
* Leitura direta do JSON
* Código procedural

## app.py

```python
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
```

---

## Commit

```bash
git add .
git commit -m "feat: leitura simples de usuarios json estilo junior"
```

---

# Commit 2 — Estilo Pleno

## Características

* Uso de funções
* Context manager (`with`)
* Código reutilizável
* Melhor separação

## app.py

```python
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
```

---

## Commit

```bash
git add .
git commit -m "refactor: organiza leitura e processamento estilo pleno"
```

---

# Commit 3 — Estilo Sênior

## Características

* Dataclass
* Type hints
* Arquitetura limpa
* Responsabilidade separada
* Preparado para testes
* Fácil manutenção
* Código escalável

---

## app.py

```python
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
```

---

# Commit

```bash
git add .
git commit -m "refactor: aplica arquitetura orientada a objetos estilo senior"
```

---

# Resultado didático

Você conseguirá mostrar claramente:

| Nível  | Características                   |
| ------ | --------------------------------- |
| Júnior | Resolve problema rapidamente      |
| Pleno  | Organiza e reutiliza              |
| Sênior | Escala, mantém e prepara evolução |

---

# Melhor forma de navegar

## Opção 1 — Commits

```bash
git log --oneline
```

Depois:

```bash
git checkout HASH
```

---

# Opção 2 — Branches (mais visual)

## Criar branches

```bash
git branch junior
git branch pleno
git branch senior
```

---

## Navegar

```bash
git checkout junior
git checkout pleno
git checkout senior
```

---

# Sugestão EXTRA (fica MUITO profissional)

Adicione tags:

```bash
git tag junior-v1
git tag pleno-v2
git tag senior-v3
```

Então:

```bash
git checkout senior-v3
```

---

# Sugestão de README profissional

```md
# Evolução Técnica Python com Git

Este projeto demonstra diferentes níveis de maturidade
de desenvolvimento utilizando o mesmo problema:

- Junior
- Pleno
- Senior

## Objetivo

Demonstrar:
- organização
- arquitetura
- legibilidade
- escalabilidade
- boas práticas

## Navegação

### Junior

git checkout junior-v1

### Pleno

git checkout pleno-v2

### Senior

git checkout senior-v3
```

---

Você também pode evoluir isso para:

* FastAPI
* Flask
* Django
* Testes unitários
* Clean Architecture
* SOLID
* Design Patterns
* Docker
* CI/CD
* Logs
* Banco de dados
* Repository Pattern real
* API REST completa

Aí vira praticamente um curso inteiro de evolução técnica via Git.

