<p align="center">
  <img src="assets/banner.svg" alt="Punk Studio, mix et master pop punk façon Jerry Finn" width="100%">
</p>

<p align="center">
  <img alt="Aucune installation" src="https://img.shields.io/badge/installation-aucune-6d28d9?style=flat-square">
  <img alt="100% navigateur" src="https://img.shields.io/badge/100%25-navigateur-15803d?style=flat-square">
  <img alt="Aucun envoi de fichier" src="https://img.shields.io/badge/fichiers-restent%20chez%20toi-6d28d9?style=flat-square">
  <img alt="Web Audio API" src="https://img.shields.io/badge/Web%20Audio-API-15803d?style=flat-square">
</p>

**Punk Studio** prépare, mixe et masterise tes morceaux pop punk dans le son des années 2000 : celui de blink-182, Sum 41, Simple Plan, New Found Glory. Il s'inspire de la méthode de **Jerry Finn**, le mixeur de *Enema of the State*.

Tu déposes tes pistes brutes sorties de ta DAW. L'outil les mesure, propose un mix et une recette de plugins à recopier, puis envoie le tout au mastering. Tout se calcule dans ton navigateur : aucun fichier n'est envoyé nulle part.

---

## En 3 onglets

### 1 · Mix

<img src="assets/mix.png" alt="Onglet Mix" width="100%">

Dépose tes pistes une par une, ou un morceau complet.

- **Reconnaissance des instruments** d'après le nom du fichier : grosse caisse, caisse claire, toms, cymbales, basse, guitares, riff, solo, voix, chœurs.
- **Niveaux d'abord** : chaque piste est ramenée à un volume de départ commun avant tout traitement.
- **Balance mesurée** : l'outil écoute son propre mix, compare chaque famille (batterie, voix, guitares, basse) à sa cible, et ajuste les faders. Boutons +/− pour corriger.
- **Traitement par instrument** : EQ, compression façon Finn (attaque lente, relâchement rapide), batterie écrasée en parallèle, plaque de réverb sur la caisse claire, slapback sur la voix.
- **Automatismes** : la voix reste devant, les refrains montent, les solos de guitare ressortent, les guitares laissent la place à la voix.
- **Recette pour ta DAW** : pour chaque piste, la chaîne de plugins avec les réglages, à recopier.
- **Entraîne ton oreille** : coupe une étape (EQ, compression, réverbs, automatismes) et compare à volume égal.
- **Export** du mix en WAV 24 bits, ou envoi direct au master.

### 2 · Master

<img src="assets/master.png" alt="Onglet Master" width="100%">

Une seule cible, pas de menu à rallonge : le **son pop punk des années 2000**, mesuré sur 21 morceaux de référence.

- Volume calé automatiquement (environ −7 LUFS).
- Spectre de ton morceau affiché face à la cible.
- Bascule Original / Master à volume égal.
- Réglages Grave et Brillance, export WAV 24 bits.

### Méthode Finn

<img src="assets/finn.png" alt="Onglet Méthode Finn" width="100%">

Un manuel intégré, pensé pour apprendre en regardant.

- Les 5 principes de Finn.
- **Les noms de pistes que l'outil attend**, instrument par instrument.
- L'enregistrement avec ton matériel : plan de micros, ordre de la session.
- Un lexique en images (Low Cut, Q, ratio, attaque, pré-délai, LUFS…).
- Les gestes de base dans Bitwig.
- Une fiche par instrument, avec les réglages pas à pas.

Chaque info est étiquetée : **★ documentée** (interviews), **◇ rapportée** (témoignages) ou **○ pratique du style**.

---

## Bien nommer tes pistes

L'outil reconnaît chaque instrument à son nom. Renomme tes pistes **avant** l'export.

| Instrument | Nom conseillé | Aussi reconnu |
|---|---|---|
| Grosse caisse | `Kick` | GC, BD, Bass drum |
| Caisse claire | `Snare` | Caisse claire, CC |
| Toms | `Tom 1`, `Tom 2` | tout nom avec « tom » |
| Charleston | `Hihat` | HH, Hat |
| Cymbales | `OH L`, `OH R` | Overhead, Crash, Ride |
| Pièce | `Room` | Ambiance |
| Basse | `Bass` | Basse |
| Guitares rythmiques | `Guitare L`, `Guitare R` | Gtr, Rythmique |
| Guitare riff | `Riff` | Guitare riff |
| Guitare solo | `Solo 1`, `Solo 2` | Guitare solo, Guitare lead |
| Voix | `Lead 1`, `Lead 2` | Voix, Chant, Vox |
| Chœurs | `Harmo 1` | Chœurs, Backing |

> **Attention** : « Lead » tout seul désigne la **voix**. Pour une guitare, écris `Guitare lead` ou `Solo`. Le tableau complet et les pièges sont dans l'onglet *Méthode Finn*.

---

## Utiliser

**En ligne** : active GitHub Pages sur ce dépôt (*Settings → Pages → branche `main`, dossier racine*). L'outil est alors sur `https://<ton-compte>.github.io/punk-studio/`.

**En local** : ouvre `index.html` dans Chrome, Edge ou Firefox. Si le limiteur du mastering est bloqué en `file://`, lance un petit serveur :

```bash
npx serve .
```

## Structure

```
punk-studio/
├── index.html        la page complète (générée)
├── limiter.js        limiteur du mastering (AudioWorklet)
├── build.py          assemble les sources en index.html
├── src/
│   ├── mix.html      onglet Mix
│   ├── master.html   onglet Master
│   └── method.html   onglet Méthode Finn
└── assets/           bannière et captures
```

Pour modifier un onglet, édite le fichier dans `src/`, puis régénère la page :

```bash
python3 build.py
```

## Limites

- Les effets sont ceux du navigateur, plus simples que des plugins pro. Le mix sert de **maquette, de référence et d'exercice d'écoute**.
- Pour un mix final, recopie la recette dans ta DAW avec tes plugins et règle à l'oreille.
- Aucun lien avec Jerry Finn ou ses ayants droit : l'outil s'appuie sur des interviews et des pratiques publiques du style.

---

<p align="center"><sub>Fait avec du bruit, de la compression et trop de café.</sub></p>
