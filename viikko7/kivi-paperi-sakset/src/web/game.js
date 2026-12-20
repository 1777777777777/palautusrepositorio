const kentta = (id) => document.getElementById(id);
const tila = kentta("tila");
const uusi = kentta("uusi");
const viesti = kentta("viesti");
const siirrot = kentta("siirrot");
const napit = document.querySelectorAll("[data-siirto]");
const nimet = { k: "Kivi", p: "Paperi", s: "Sakset" };
const pistekentat = ["eka-pisteet", "toka-pisteet", "tasapelit"];

let ottelu = null;
let pelimuoto;
let ensimmainen = null;
let odottaa = false;

async function pyyda(polku, data) {
  const vastaus = await fetch(polku, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const tulos = await vastaus.json();
  if (!vastaus.ok) throw new Error(tulos.virhe);
  return tulos;
}

function odotus(arvo) {
  odottaa = arvo;
  tila.disabled = arvo;
  uusi.disabled = arvo;
  napit.forEach((nappi) => { nappi.disabled = arvo || !ottelu; });
}

function naytaPisteet(pisteet) {
  pistekentat.forEach((id, i) => { kentta(id).textContent = pisteet[i]; });
}

async function aloita() {
  if (odottaa) return;
  pelimuoto = tila.value;
  const kaksi = pelimuoto === "a";
  ottelu = null;
  ensimmainen = null;
  siirrot.hidden = true;
  kentta("eka-nimi").textContent = kaksi ? "Pelaaja 1" : "Sinä";
  kentta("toka-nimi").textContent = kaksi ? "Pelaaja 2" : "Tekoäly";
  naytaPisteet([0, 0, 0]);
  viesti.textContent = "Aloitetaan peliä…";
  odotus(true);
  try {
    const tulos = await pyyda("/ottelu", { tila: pelimuoto });
    ottelu = tulos.ottelu;
    viesti.textContent = kaksi ? "Pelaaja 1, valitse siirtosi" : "Valitse siirtosi";
  } catch {
    viesti.textContent = "Peliä ei voitu aloittaa. Kokeile uudelleen.";
  } finally {
    odotus(false);
  }
}

async function pelaa(siirto) {
  if (!ottelu || odottaa) return;
  const kaksi = pelimuoto === "a";
  if (kaksi && ensimmainen === null) {
    ensimmainen = siirto;
    siirrot.hidden = true;
    viesti.textContent = "Pelaaja 2, valitse siirtosi";
    return;
  }

  odotus(true);
  siirrot.hidden = true;
  try {
    const tulos = await pyyda("/kierros", {
      ottelu,
      eka: kaksi ? ensimmainen : siirto,
      toka: kaksi ? siirto : null,
    });
    naytaPisteet(tulos.pisteet);
    const tulokset = kaksi
      ? ["Tasapeli!", "Pelaaja 1 voitti!", "Pelaaja 2 voitti!"]
      : ["Tasapeli!", "Voitit kierroksen!", "Tekoäly voitti kierroksen!"];
    viesti.textContent = tulokset[tulos.voittaja];
    const [eka, toka] = tulos.siirrot.map((valinta) => nimet[valinta]);
    siirrot.textContent = kaksi
      ? `Pelaaja 1: ${eka} · Pelaaja 2: ${toka}. Pelaaja 1 aloittaa seuraavan kierroksen.`
      : `Sinä: ${eka} · Tekoäly: ${toka}`;
    siirrot.hidden = false;
  } catch {
    viesti.textContent = "Kierros epäonnistui. Aloita uusi peli.";
    ottelu = null;
  } finally {
    ensimmainen = null;
    odotus(false);
  }
}

kentta("asetukset").addEventListener("submit", (tapahtuma) => {
  tapahtuma.preventDefault();
  aloita();
});
tila.addEventListener("change", aloita);
napit.forEach((nappi) => nappi.addEventListener("click", () => pelaa(nappi.dataset.siirto)));
aloita();
