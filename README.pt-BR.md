# ARA 1782 — Guia de Esportes Paralímpicos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1782 logo">

> Classificação, equipamentos e cenários — um primeiro mapa respeitoso do esporte paralímpico.

## O que faz

Busca em um guia interno de 12 modalidades paralímpicas por nome, equipamento ou nota de classificação, com filtros de estação e cenário (quadra, piscina, pista, campo, neve, gelo). Cada cartão explica como a classificação funciona na modalidade e o equipamento principal, para entender por que as classes existem: competição justa.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, determinística)

```console
$ ./bin/ara1782 demo
ARA 1782 Classification, equipment and settings — a respectful first map of Paralympic sport.
Sports found: 12
Summer: 10
Winter: 2
Settings covered: 5
- Para athletics (summer/track) — T/F classes by impairment and event · racing wheelchair, prosthetic blade, guide runner
- Para swimming (summer/pool) — S/SB/SM classes by stroke impact · tapper for blind swimmers, starting platform
- Wheelchair basketball (summer/court) — player points 1.0-4.5, team cap on court · sports wheelchair, standard hoop height
- Goalball (summer/court) — B1-B3 visual classes, all wear eyeshades · ball with bells, tactile court lines
- Boccia (summer/court) — BC1-BC4, ramp allowed in BC3 · soft leather balls, ramp, pointer
- Para judo (summer/court) — J1/J2 visual classes by weight · tatami, judogi with tactile grip marks
- Wheelchair rugby (summer/court) — 0.5-3.5 points, mixed teams · reinforced rugby wheelchair, gloves
- Sitting volleyball (summer/court) — VS1/VS2, seated contact rule · lower net, smaller court
- Para cycling (summer/track) — C/H/T/B classes incl. tandem pilots · handcycle, tricycle, tandem bicycle
- Para alpine skiing (winter/snow) — standing, sitting and vision classes · sit-ski, outriggers, guide skier
- Para ice hockey (winter/ice) — lower-limb impairment, mixed teams · sled, two sticks with picks
- Wheelchair tennis (summer/court) — open and quad divisions · tennis wheelchair, two bounces allowed
* Classification groups athletes by how impairment affects the sport — fairness, not labels.
* Official classes come from IPC/federation classifiers, never from this guide.
```

## Como rodar

```console
./bin/ara1782 serve        # http://127.0.0.1:17820
./bin/ara1782 guide exemplo/consulta.json
./bin/ara1782 grafico assets/grafico.svg
make check
```

Só local: o servidor escuta em `127.0.0.1:17820`. Sem rede, sem telemetria, sem dependências — só biblioteca padrão de Python. A interface web é trilíngue completa (seletor EN/PT/ES, preferência salva no navegador, inglês padrão).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1782","porta":17820}` · `GET /api/demo` · `POST /api/guide` with the example JSON.

## Testes

`make check` roda os testes (incluindo cobertura trilíngue de UI/READMEs), regenera o gráfico e compara byte a byte, e roda a demo mais o comando principal no exemplo incluído.

## Privacidade

Tudo roda na sua máquina. Seus dados nunca saem de `127.0.0.1`; a única preferência guardada é o idioma da interface no localStorage.

## Limites honestos

Guia introdutório apenas — não decide elegibilidade nem classificação. A classificação oficial é específica de cada modalidade e feita por classificadores treinados via IPC e federações internacionais; notas de equipamento são simplificadas.

## Licença

MIT © 2026 allyxzs
