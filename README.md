# Punk Studio

Studio de mixage et de mastering pop punk qui tourne dans le navigateur, dans l'esprit de **Jerry Finn** (blink-182, *Enema of the State*).

Tu déposes tes pistes brutes exportées de ta DAW. L'outil les analyse, les mixe, puis masterise le tout vers le son pop punk des années 2000. Rien n'est envoyé sur un serveur : tout se calcule dans ton navigateur (Web Audio API).

## Les 3 onglets

### 1 · Mix
- **Reconnaissance des pistes** d'après leur nom : kick, caisse claire, toms, cymbales, basse, guitares, riff, solo, voix lead, chœurs… Tu peux corriger à la main.
- **Niveaux** : chaque piste est ramenée à un niveau de travail commun (moyenne autour de −18 dBFS) avant tout traitement.
- **Traitement par instrument** : EQ, compression façon Finn (attaque lente, relâchement rapide), batterie écrasée en parallèle, plaque sur la caisse claire, slapback sur la voix, de-esser.
- **Balance mesurée après traitement** : l'outil mesure chaque groupe (batterie, voix, guitares, basse…) dans le mix et ajuste les faders. Boutons +/− par groupe.
- **Automatismes** : suivi du volume de la voix, refrains qui montent, solos de guitare mis en avant, guitares qui laissent la place à la voix.
- **Recette pour Bitwig** : pour chaque piste, la chaîne de plugins à recopier (Pro-Q 3, CLA-76, dbx 160, LA-2A, VintageVerb…).
- **Entraîne ton oreille** : coupe une étape (EQ, compression, réverbs, automatismes, colle) et compare, toujours à volume égal.
- **Export** du mix en WAV, ou envoi direct au master.

### 2 · Master
- Une seule cible : le son pop punk des années 2000, mesuré sur 21 morceaux (blink-182, Sum 41, Simple Plan, New Found Glory…).
- Volume calé automatiquement sur la cible (environ −7 LUFS).
- Comparaison original / master à volume égal, réglages Grave et Brillance, export WAV 24 bits.

### Méthode Finn
Un manuel intégré : comment Finn enregistrait et mixait, instrument par instrument, avec les équivalents en plugins, un plan de micros, un lexique illustré et les gestes de base dans Bitwig. Chaque info est étiquetée : documentée, rapportée ou pratique classique du style.

## Utilisation

Ouvre `index.html` dans un navigateur récent (Chrome, Edge, Firefox). Aucune installation.

Pour le mettre en ligne : active **GitHub Pages** sur ce dépôt (Settings → Pages → branche `main`, dossier racine).

> Le limiteur du mastering charge `limiter.js` comme module audio. Certains navigateurs le bloquent quand la page est ouverte en `file://`. Dans ce cas, passe par GitHub Pages ou un petit serveur local (`npx serve .`).

## Structure

| Fichier | Rôle |
|---|---|
| `index.html` | La page complète, générée |
| `limiter.js` | Limiteur du mastering (AudioWorklet) |
| `src/mix.html` | Code source de l'onglet Mix |
| `src/master.html` | Code source de l'onglet Master |
| `src/method.html` | Contenu de l'onglet Méthode Finn |
| `build.py` | Assemble les trois sources en un seul `index.html` |

Pour modifier un onglet, édite le fichier dans `src/`, puis régénère la page :

```bash
python3 build.py
```

## Limites

- Les effets sont ceux du navigateur, plus simples que des plugins pro : le mix sert de maquette, de référence ou d'exercice d'écoute.
- Pour un mix final, recopie la recette dans ta DAW avec tes plugins et règle à l'oreille.
