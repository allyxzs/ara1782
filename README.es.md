# ARA 1782 — Guía de Deportes Paralímpicos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1782 logo">

> Clasificación, equipamiento y escenarios: un primer mapa respetuoso del deporte paralímpico.

## Qué hace

Busca en una guía interna de 12 deportes paralímpicos por nombre, equipamiento o nota de clasificación, con filtros de temporada y escenario (cancha, piscina, pista, campo, nieve, hielo). Cada tarjeta explica cómo funciona la clasificación en ese deporte y el equipamiento clave, para entender por qué existen las clases: competencia justa.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (sin conexión, determinista)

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

## Cómo ejecutarlo

```console
./bin/ara1782 serve        # http://127.0.0.1:17820
./bin/ara1782 guide exemplo/consulta.json
./bin/ara1782 grafico assets/grafico.svg
make check
```

Solo local: el servidor escucha en `127.0.0.1:17820`. Sin red, sin telemetría, sin dependencias: solo biblioteca estándar de Python. La interfaz web es trilingüe completa (selector EN/PT/ES, preferencia guardada en el navegador, inglés por defecto).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1782","porta":17820}` · `GET /api/demo` · `POST /api/guide` with the example JSON.

## Pruebas

`make check` ejecuta las pruebas (incluida la cobertura trilingüe de UI/READMEs), regenera el gráfico y lo compara byte a byte, y ejecuta la demo más el comando principal con el ejemplo incluido.

## Privacidad

Todo corre en tu máquina. Tus datos nunca salen de `127.0.0.1`; la única preferencia guardada es el idioma de la interfaz en localStorage.

## Límites honestos

Guía introductoria solamente: no decide elegibilidad ni clasificación. La clasificación oficial es específica de cada deporte y la realizan clasificadores capacitados mediante el IPC y las federaciones internacionales; las notas de equipamiento son simplificadas.

## Licencia

MIT © 2026 allyxzs
