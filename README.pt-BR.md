# ARA 1706 — Trail Running Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1706 logo">

> Rotas, altimetria e equipamento — seu caderno de trilha, offline.

## O que faz

Guarda rotas de trilha com perfil de altimetria, calcula ganho, perda, inclinação máxima e um índice de dificuldade, e controla o peso do equipamento com checklist de itens essenciais.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (offline, determinística)

```console
$ ./bin/ara1706 demo
Serra Azul Loop: 18.0 km | gain 1270 m | loss 1070 m | steepest 22.2% | difficulty 9.4/10
Rio Claro Traverse: 12.5 km | gain 390 m | loss 370 m | steepest 10.2% | difficulty 5.0/10
gear packed 2.05 kg | essentials 4/5 | missing: rain jacket
```

## Como rodar

```console
./bin/ara1706 serve        # http://127.0.0.1:17060
./bin/ara1706 notebook exemplo/trilhas.json
./bin/ara1706 grafico assets/grafico.svg
make check
```

Só local: o servidor escuta em `127.0.0.1:17060`. Sem rede externa, sem telemetria, sem dependências — só biblioteca padrão. A interface web é trilíngue completa (seletor EN/PT/ES, preferência salva no navegador, inglês por padrão).

## API

`GET /api/health` → `{"ok":true,"agente":"ara1706","porta":17060}` · `GET /api/demo` · `POST /api/notebook` com o JSON de exemplo.

## Testes

`make check` roda a suíte de testes (incluindo cobertura trilíngue de UI/READMEs), regenera o gráfico e confere byte a byte, e executa a demo e o comando principal no exemplo incluído.

## Privacidade

Tudo roda na sua máquina. Seus dados nunca saem de `127.0.0.1`; a única preferência guardada é o idioma da interface no localStorage.

## Limites honestos

Os dados da demo são fictícios e determinísticos. As fórmulas estão documentadas no código e são intencionalmente simples; trate as saídas como estimativas de planejamento.

⚠️ Confira condições oficiais da trilha, clima e interdições antes de sair; este caderno não substitui orientação local.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
