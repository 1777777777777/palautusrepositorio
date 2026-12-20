from abc import ABC, abstractmethod
from tuomari import Tuomari


class KiviPaperiSakset(ABC):
    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self.onko_ok_siirto(ekan_siirto) and self.onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if tuomari.ottelun_voittaja is not None:
                print(f"Pelaaja {tuomari.ottelun_voittaja} voitti pelin!")
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def _toisen_siirto(self, ensimmaisen_siirto):
        pass

    @staticmethod
    def onko_ok_siirto(siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
