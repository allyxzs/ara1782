# ARA 1782 — Paralympic Sports Guide

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1782 logo">

> Classification, equipment and settings — a respectful first map of Paralympic sport.

## What it does

Searches a built-in guide to 12 Paralympic sports by name, equipment or classification note, filtered by season and setting (court, pool, track, field, snow, ice). Each card explains how classification works in that sport and the key equipment, so newcomers understand why classes exist: fair competition.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, deterministic)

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

## Run it

```console
./bin/ara1782 serve        # http://127.0.0.1:17820
./bin/ara1782 guide exemplo/consulta.json
./bin/ara1782 grafico assets/grafico.svg
make check
```

Local only: the server binds to `127.0.0.1:17820`. No network calls, no telemetry, no dependencies — Python standard library only. The web UI is fully trilingual (EN/PT/ES selector, preference saved in your browser, English by default).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1782","porta":17820}` · `GET /api/demo` · `POST /api/guide` with the example JSON.

## Tests

`make check` runs the test suite (including trilingual UI/README coverage), regenerates the chart and diffs it byte-for-byte, and runs the demo plus the main command on the bundled example.

## Privacy

Everything runs on your machine. Your data never leaves `127.0.0.1`; the only stored preference is the UI language in localStorage.

## Honest limits

Introductory guide only — not an eligibility or classification decision. Official classification is sport-specific and done by trained classifiers through the IPC and international federations; equipment notes are simplified.

## License

MIT © 2026 allyxzs
