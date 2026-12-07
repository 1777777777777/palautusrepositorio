from tkinter import ttk, constants, StringVar


class Kayttoliittyma:
    def __init__(self, sovelluslogiikka, root):
        self._sovelluslogiikka = sovelluslogiikka
        self._root = root

    def kaynnista(self):
        self._arvo_var = StringVar()
        self._arvo_var.set(self._sovelluslogiikka.arvo())
        self._syote_kentta = ttk.Entry(master=self._root)

        tulos_teksti = ttk.Label(textvariable=self._arvo_var)

        summa_painike = ttk.Button(
            master=self._root,
            text="Summa",
            command=self._summaa
        )

        erotus_painike = ttk.Button(
            master=self._root,
            text="Erotus",
            command=self._vahenna
        )

        self._nollaus_painike = ttk.Button(
            master=self._root,
            text="Nollaus",
            command=self._nollaa
        )

        self._kumoa_painike = ttk.Button(
            master=self._root,
            text="Kumoa",
            command=self._kumoa
        )

        tulos_teksti.grid(columnspan=4)
        self._syote_kentta.grid(columnspan=4, sticky=(constants.E, constants.W))
        summa_painike.grid(row=2, column=0)
        erotus_painike.grid(row=2, column=1)
        self._nollaus_painike.grid(row=2, column=2)
        self._kumoa_painike.grid(row=2, column=3)

    def _lue_arvo(self):
        try:
            return int(self._syote_kentta.get())
        except ValueError:
            return 0

    def _summaa(self):
        self._sovelluslogiikka.plus(self._lue_arvo())
        self._paivita_nakyma()

    def _vahenna(self):
        self._sovelluslogiikka.miinus(self._lue_arvo())
        self._paivita_nakyma()

    def _nollaa(self):
        self._sovelluslogiikka.nollaa()
        self._paivita_nakyma()

    def _kumoa(self):
        self._sovelluslogiikka.kumoa()
        self._paivita_nakyma()

    def _paivita_nakyma(self):
        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(self._sovelluslogiikka.arvo())
