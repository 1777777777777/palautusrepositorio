from peli import luo_peli


def main():
    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()
        peli = luo_peli(vastaus)

        if peli is None:
            break

        print(
            "Peli päättyy, kun jompikumpi saavuttaa vähintään kolme voittoa kahden voiton johdolla, tai virheelliseen siirtoon (muu kuin k, p tai s)."
        )
        peli.pelaa()


if __name__ == "__main__":
    main()
