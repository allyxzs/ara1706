# ARA 1706 — Trail Running Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1706 logo">

> Routes, elevation and gear — your trail notebook, offline.

## What it does

Keeps trail routes with elevation profiles, computes gain, loss, steepest grade and a difficulty score, and tracks gear weight with an essentials checklist for each outing.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, deterministic)

```console
$ ./bin/ara1706 demo
Serra Azul Loop: 18.0 km | gain 1270 m | loss 1070 m | steepest 22.2% | difficulty 9.4/10
Rio Claro Traverse: 12.5 km | gain 390 m | loss 370 m | steepest 10.2% | difficulty 5.0/10
gear packed 2.05 kg | essentials 4/5 | missing: rain jacket
```

## Run it

```console
./bin/ara1706 serve        # http://127.0.0.1:17060
./bin/ara1706 notebook exemplo/trilhas.json
./bin/ara1706 grafico assets/grafico.svg
make check
```

Local only: the server binds to `127.0.0.1:17060`. No network calls, no telemetry, no dependencies — standard library only. The web UI is fully trilingual (EN/PT/ES selector, preference saved in your browser, English by default).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1706","porta":17060}` · `GET /api/demo` · `POST /api/notebook` with the example JSON.

## Tests

`make check` runs the test suite (including trilingual UI/README coverage), regenerates the chart and diffs it byte-for-byte, and runs the demo plus the main command on the bundled example.

## Privacy

Everything runs on your machine. Your data never leaves `127.0.0.1`; the only stored preference is the UI language in localStorage.

## Honest limits

Deterministic demo data is fictional. Formulas are documented in the code and intentionally simple; treat outputs as planning estimates.

⚠️ Check official trail conditions, weather and closures before heading out; this notebook does not replace local guidance.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
