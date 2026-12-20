from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu


def luo_peli(tyyppi):
    if tyyppi.endswith("a"):
        return KPSPelaajaVsPelaaja()
    if tyyppi.endswith("b"):
        return KPSTekoaly(Tekoaly())
    if tyyppi.endswith("c"):
        return KPSTekoaly(TekoalyParannettu(10))

    return None
