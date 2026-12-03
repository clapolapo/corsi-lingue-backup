# Studio delle lingue

## Cosa esiste (dicembre 2026)
- Due corsi "in 2000 parole", russo e spagnolo, in `output/lingue/` (libro PDF, 41 tracce MP3, pagina interattiva). Dettagli in `output/lingue/LEGGIMI.md`.
- Spiegazioni in italiano (scelta del titolare). Spagnolo di Spagna.
- Pagine interattive private: russo https://claude.ai/artifact/XqqguCUbaYDbeqgG464SXw · spagnolo https://claude.ai/artifact/SLJLE7EAPoCoUD59N9C393
- Copia di tutto il lavoro sul GitHub del titolare, repository privato https://github.com/clapolapo/jarvis-palestra (ramo `main`). Il repository `gabrieleponchia11-svg/jarvis-starter` da qui è in sola lettura.

## Come sono stati fatti (per rifarli o correggerli)
- Parole: lista di frequenza OpenSubtitles 2018 (hermitdave/FrequencyWords su GitHub), lemmatizzata (pymorphy3 per il russo, simplemma per lo spagnolo), ripulita, più parole essenziali (numeri, giorni, mesi, palestra). Copertura misurata: 86% (russo) e 87% (spagnolo) delle parole dei dialoghi di film e serie.
- Audio: voci neurali Piper via sherpa-onnx (modelli dalle release GitHub `k2-fsa/sherpa-onnx`, tag `tts-models`). Russo Irina + Dmitri, spagnolo Sharvard F + M, italiano Paola. Hugging Face non è raggiungibile da qui.
- Russo: l'accento tonico viene forzato da `ru_tts.py` (espeak-ng con il dizionario Piper → IPA, accento spostato secondo il segno ´ del libro, inferenza ONNX diretta). Mai passare il segno U+0301 a espeak: lo interpreta male.
- Controlli fatti: validatore delle lezioni, confronto degli accenti russi con il dizionario espeak (corrette 148 forme sbagliate), trascrizione degli audio con Whisper (errori medi 3–8%), indice del PDF verificato pagina per pagina.
- Testi e programmi in `output/lingue/_sorgenti/`.
