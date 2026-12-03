# Corsi di lingua — backup

Backup completo di due "siti" (artifact Claude) creati in una sessione Cloud:

- **Spagnolo in 2000 parole · audio** — `Spagnolo-2000-parole/`
- **Russo in 2000 parole · audio** — `Russo-2000-parole/`

Ogni cartella contiene il corso completo:

- `index.html` — la pagina/app del corso
- `data.json` — il contenuto (le ~2000 parole/frasi)
- `audio/` — 41 file audio `.mp3` (la voce)

## Perché esiste

Serve a **non perdere il lavoro** se gli artifact originali vengono cancellati.
Questa è una copia fedele di tutti i file (verificata con sha256 al momento del salvataggio).

## Artifact originali (riferimento)

- Spagnolo → slug `cd26476e-dc7f-425c-ba4c-22d8666d8072`
- Russo → slug `f9c3dda2-a2b9-410e-9d36-4531503e816e`

## Come usarli

**Basta un doppio clic su `index.html`** dentro la cartella della lingua: il corso si
apre nel browser, offline, **con le lezioni e gli audio** — non serve internet.

(La pagina è stata resa "autosufficiente": le lezioni sono incorporate dentro
`index.html`, così non deve più andare a prendere file esterni, cosa che i browser
bloccano quando si apre un file dal disco. Il file `data.json` resta nella cartella
come copia del contenuto.)

In alternativa, Galiberto può **ri-pubblicarli come artifact online** (due link web).

Salvato il 2026-12-03 · pagina resa autosufficiente lo stesso giorno.
