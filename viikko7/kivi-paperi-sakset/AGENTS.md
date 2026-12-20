# Project instructions

- Run commands from `viikko7/kivi-paperi-sakset` (where `pyproject.toml` and `uv.lock` are).
- This `uv` project pins Python 3.14; use `uv run --locked` when running commands.
- Edit `viikko7/kivi-paperi-sakset`; leave `viikko7/kivi-paperi-sakset-original` untouched unless asked.
- See `README.md` for the Robot Framework browser tests; the suite starts its own server on a free port.
- For a terminal smoke test in PowerShell, `'a', 'k', 's', 'q', 'q', 'q' | uv run --locked python src/index.py` plays one human-vs-human round and exits.
- kyseessä on uv-projekti
- olemassa olevaa koodia tulee hyödyntää mahdollisimman paljon, eikä pelilogiikkaa saa toteuttaa uudelleen
- jos käytössäsi on Mac, sovellus ei saa käyttää porttia 5000, joka on Macissa varattu
