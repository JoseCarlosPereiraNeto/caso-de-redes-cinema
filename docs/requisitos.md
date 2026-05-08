# Requisitos e Regras de Negócio

## Escopo

O sistema apoia uma rede de cinemas no controle básico de unidades, filmes, sessões e público registrado. A implementação foi limitada ao caso de uso de registrar público, mantendo os demais requisitos como visão geral do domínio.

## Requisitos funcionais principais

RF01 — Consultar cinemas cadastrados  
O sistema deve permitir a consulta das unidades de cinema existentes.

RF02 — Consultar filmes em cartaz  
O sistema deve permitir a consulta dos filmes exibidos pela rede, com dados básicos como título, gênero e classificação.

RF03 — Consultar sessões disponíveis  
O sistema deve listar sessões cadastradas, informando cinema, filme, sala, data, horário e público registrado.

RF04 — Registrar público da sessão  
O sistema deve permitir que o funcionário informe a quantidade de espectadores presentes em uma sessão.

RF05 — Consultar totais de público  
O sistema deve permitir a totalização de público por sessão, filme ou cinema.

RF06 — Consultar programação pelo espectador  
O sistema deve permitir que o espectador consulte filmes e sessões disponíveis.

## Regras de negócio essenciais

RN01 — Sessão vinculada  
Toda sessão deve estar ligada a um cinema e a um filme.

RN02 — Público não negativo  
A quantidade de público registrada não pode ser menor que zero.

RN03 — Limite de capacidade  
O público registrado em uma sessão não pode ultrapassar a capacidade do cinema onde ela ocorre.

RN04 — Identificação da sessão  
Toda sessão deve possuir sala, data e horário.

RN05 — Filme em mais de um cinema  
Um filme pode aparecer em sessões de cinemas diferentes.

RN06 — Cinema com várias sessões  
Um cinema pode possuir várias sessões cadastradas.

RN07 — Total de público  
O público total de um filme ou cinema deve ser calculado pela soma das sessões correspondentes.

## Requisito implementado

O código implementa completamente o **RF04 — Registrar público da sessão**.

Esse requisito usa:

- tela de menu no terminal;
- controller para receber a solicitação;
- service para aplicar as regras RN02 e RN03;
- repository para acessar o SQLite;
- banco `cinema.db` para persistência.
