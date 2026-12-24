# sbx-poc

Repository di prova per agenti AI che lavorano in sandbox e consegnano solo tramite pull request.

`durata.py` converte una durata in secondi:

```bash
python3 durata.py 1h30m   # 5400
```

Sono ammesse solo sequenze di numeri interi seguiti da `h`, `m` o `s`; ogni altro testo è un errore.

Test: `python3 -m unittest -v`. Regole per gli agenti: [AGENTS.md](AGENTS.md).
