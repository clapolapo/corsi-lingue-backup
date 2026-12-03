# Corsi di lingua — Russo e Spagnolo (2000 parole + audio)

Repository unica con **tutto** il materiale dei due corsi di lingua.
Consolidata qui il 2026-12-03: il materiale utile è stato recuperato dal vecchio
progetto `jarvis-palestra` (nato da una sessione su telefono e ora da dismettere),
tenendo **solo le lingue** e lasciando fuori il resto.

## Cosa c'è

### Corsi pronti all'uso
Cartelle `Russo-2000-parole/` e `Spagnolo-2000-parole/`, ognuna con:
- `index.html` — l'app del corso: **doppio clic e si apre**, offline, con lezioni e audio
- `<Lingua>_2000_parole.pdf` — il libro completo in PDF
- `data.json` — il contenuto (~2000 parole/frasi), già incorporato anche dentro `index.html`
- `audio/` — 41 file `.mp3` (la voce)

### Materiale sorgente (per ricostruire o modificare i corsi)
- `_sorgenti/russo/` e `_sorgenti/spagnolo/` — le lezioni L00–L40 in formato dati
- `_sorgenti/script/` — gli script che generano libro, pagina e audio (liste di parole,
  TTS, template, ecc.)

### Note
- `NOTE-lingue.md` — appunti sulle lingue.

## Come usarli
**Doppio clic su `index.html`** nella cartella della lingua → si apre nel browser,
offline, con lezioni e audio. In alternativa, Galiberto può ri-pubblicarli come
artifact online.

(La pagina è "autosufficiente": le lezioni sono dentro `index.html`, così non deve
andare a prendere file esterni — cosa che il browser blocca quando si apre un file
dal disco.)

## Riferimenti
- Artifact originali: Spagnolo `cd26476e-dc7f-425c-ba4c-22d8666d8072`,
  Russo `f9c3dda2-a2b9-410e-9d36-4531503e816e`.
