# ARA 1706 — Trail Running Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1706 logo">

> Rutas, altimetría y equipo — tu cuaderno de sendero, sin conexión.

## Qué hace

Guarda rutas de sendero con perfil de altimetría, calcula ganancia, pérdida, pendiente máxima y un índice de dificultad, y controla el peso del equipo con lista de esenciales.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (sin conexión, determinista)

```console
$ ./bin/ara1706 demo
Serra Azul Loop: 18.0 km | gain 1270 m | loss 1070 m | steepest 22.2% | difficulty 9.4/10
Rio Claro Traverse: 12.5 km | gain 390 m | loss 370 m | steepest 10.2% | difficulty 5.0/10
gear packed 2.05 kg | essentials 4/5 | missing: rain jacket
```

## Cómo ejecutarlo

```console
./bin/ara1706 serve        # http://127.0.0.1:17060
./bin/ara1706 notebook exemplo/trilhas.json
./bin/ara1706 grafico assets/grafico.svg
make check
```

Solo local: el servidor escucha en `127.0.0.1:17060`. Sin red externa, sin telemetría, sin dependencias — solo biblioteca estándar. La interfaz web es trilingüe completa (selector EN/PT/ES, preferencia guardada en el navegador, inglés por defecto).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1706","porta":17060}` · `GET /api/demo` · `POST /api/notebook` con el JSON de ejemplo.

## Pruebas

`make check` ejecuta la suite de pruebas (incluida la cobertura trilingüe de UI/READMEs), regenera el gráfico y lo compara byte a byte, y corre la demo y el comando principal con el ejemplo incluido.

## Privacidad

Todo corre en tu máquina. Tus datos nunca salen de `127.0.0.1`; la única preferencia guardada es el idioma de la interfaz en localStorage.

## Límites honestos

Los datos de la demo son ficticios y deterministas. Las fórmulas están documentadas en el código y son intencionalmente simples; trata las salidas como estimaciones de planificación.

⚠️ Consulta condiciones oficiales del sendero, clima y cierres antes de salir; este cuaderno no sustituye la orientación local.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
