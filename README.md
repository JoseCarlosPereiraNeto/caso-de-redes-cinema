Aluno: José Carlos Pereira Neto
RA: 24000209

# Sistema para Rede de Cinemas

Projeto acadêmico de Engenharia de Software baseado no caso **Rede de Cinemas**.
A proposta é representar um sistema pequeno, com documentação objetiva, diagramas UML e uma implementação simples em Python.

## Ideia geral

A rede possui unidades de cinema, filmes em cartaz e sessões. O sistema organiza essas informações e implementa, de forma completa, o cadastro de filmes na rede.

## Caso de uso desenvolvido

O caso de uso implementado no código é:

**Cadastrar Filme**

Fluxo resumido:

1. O funcionário consulta os filmes cadastrados.
2. O funcionário informa os dados do novo filme (título, duração, gênero, classificação).
3. O sistema valida os dados informados.
4. O sistema grava o filme no banco SQLite.

## Organização do projeto

```text
casecinema/
├── README.md
├── cinema.db
├── docs/
│   ├── requisitos.md
│   └── uml/
└── src/
    ├── app.py
    ├── database.py
    ├── seed.py
    ├── models/
    ├── views/
    ├── controllers/
    ├── services/
    └── repositories/
```

## Camadas usadas

| Camada | Responsabilidade | Arquivo principal |
|---|---|---|
| View | Mostra o menu e recebe entradas do usuário | `src/views/filme_view.py` |
| Controller | Recebe a ação da tela e encaminha ao serviço | `src/controllers/filme_controller.py` |
| Service | Contém a lógica de negócio | `src/services/filme_service.py` |
| Repository | Acesso aos dados no banco | `src/repositories/filme_repository.py` |
| Model | Entidades de domínio | `src/models/entities.py` |
| Service | Aplica as regras de negócio do caso de uso | `src/services/sessao_service.py` |
| Repository | Faz consultas e alterações no SQLite | `src/repositories/` |
| Persistência | Guarda cinemas, filmes e sessões | `cinema.db` |

## Como executar

Primeiro, crie ou atualize o banco:

```bash
python -m src.seed
```

Depois, abra o sistema:

```bash
python -m src.app
```

No menu, use:

- `1` para listar sessões;
- `2` para registrar público;
- `0` para sair.

## Documentação

- Requisitos e regras de negócio: `docs/requisitos.md`
- Diagramas UML em PlantUML: `docs/uml/`

## Observação

O projeto não tenta implementar todos os requisitos possíveis do caso. Ele mantém o escopo enxuto e desenvolve um caso de uso completo, seguindo a proposta de MVP e integração entre documentação, UML e código.
