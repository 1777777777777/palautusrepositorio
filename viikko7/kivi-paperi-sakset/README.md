# Kivi, paperi, sakset

Käynnistä verkkoversio tästä hakemistosta:

```sh
uv run --locked python src/web.py
```

Avaa <http://127.0.0.1:8000>. Voit pelata samalla laitteella kaveria vastaan
tai valita tavallisen tai parannetun tekoälyn. Ottelu päättyy vasta, kun jompikumpi
saavuttaa vähintään kolme voittoa ja kahden voiton johdon. Tasapelit eivät kerrytä voittoja. Pelimuodon vaihto, **Uusi peli**
ja sivun lataaminen uudelleen nollaavat pistetilanteen.

Komentoriviversio toimii edelleen komennolla `uv run --locked python src/index.py`.

## Selaintestit

Asenna Chromium kerran ja aja Robot Framework -testit:

```sh
uv run --locked rfbrowser install chromium
uv run --locked robot --pythonpath src --outputdir browser tests
```

Testit käynnistävät oman paikallisen palvelimen vapaaseen porttiin. Yksittäisen
testin voi valita lisäämällä `--test "New Game Resets The Score And The AI"`
ennen `tests`-hakemistoa.
