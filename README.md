# Generatore di litofanie

**Trasforma le tue foto in litofanie da stampare in 3D, con la scatola o la base per il LED già pronta.**
Gratis e open source, di **screemerssoftware**.

![Litofania a cuore con la luce accesa](docs/cuore.png)

**[▶ Usalo subito nel browser](https://screemerss.github.io/generatore-litofanie/)** · **[⬇ Scarica il programma per Windows](https://github.com/Screemerss/generatore-litofanie/releases/latest)**

[![Sostienimi su Ko-fi](https://img.shields.io/badge/Ko--fi-Offrimi%20un%20caff%C3%A8-FF5E5B?logo=ko-fi&logoColor=white&style=for-the-badge)](https://ko-fi.com/screemerss)

## Cosa fa

- **Carichi una o più foto** (fino a 12) e vedi subito il risultato in 3D, anche **con la luce accesa**.
- **16 forme**: rettangolo, cerchio, ovale, cuore, esagono, stella, palloncino, grappolo di palloncini, torta di compleanno, numeri e lettere (per l'età), nuvola, luna, fiore, **puzzle a incastro**, pannello curvo e **lampada cilindrica**.
- **Alloggiamento per la luce** generato insieme al pannello:
  - forme piane → scatola luminosa che segue il contorno, con piede per stare in piedi e foro per il cavo;
  - pannello curvo e lampada → base con scanalatura, vano per striscia LED, LED tondo o lumino tea-light e canale per il cavo.
- **Più foto, disposte come vuoi**: automatica, una accanto all'altra (in fila o **a carosello attorno alla lampada**), una sopra l'altra o in una griglia con colonne e righe a scelta. Cambi l'ordine trascinando le miniature e per ogni foto regoli zoom, posizione e larghezza nella fila; scegli anche lo spazio tra le foto. Oppure **puzzle con una foto per ogni pezzo**.
- **Stampa veloce, normale o dettagliata**, con stima di tempo e grammi di PLA.
- File **STL chiusi e senza errori**, pronti per lo slicer.
- Interfaccia in **italiano e inglese** (si sceglie da sola in base al browser, oppure con il pulsante IT/EN).
- Nel programma per Windows: pulsante **Invia allo slicer** con lo slicer a scelta. Riconosce da solo OrcaSlicer, Bambu Studio, Creality Print, UltiMaker Cura, PrusaSlicer e altri; con «Altro programma…» puoi indicarne uno qualsiasi. Con OrcaSlicer installa anche il profilo di stampa adatto (pensato per Creality Ender-3 V3 SE, ugello 0,4).

| Lampada con base LED | Puzzle con una foto per pezzo | Torta di compleanno |
|---|---|---|
| ![Lampada](docs/lampada.png) | ![Puzzle](docs/puzzle.png) | ![Torta](docs/torta.png) |

## Come si usa

1. Aggiungi una o più foto (o trascinale nella finestra).
2. Scegli la forma, la misura e il tipo di stampa.
3. Premi **Scarica pannello** e, se vuoi la luce, **Scarica alloggiamento luce**.
4. Stampa in **PLA bianco al 100% di riempimento**.

### Consigli di stampa

- Pannelli piani: meglio in verticale (sul lato lungo), con un brim. In piano sono più veloci ma meno nitidi.
- Lampada e pannello curvo: in piedi come escono dal file, senza supporti.
- Alloggiamento: riempimento 15%, layer 0,20 mm.
- Puzzle: se i pezzi entrano duri, aumenta "Gioco tra i pezzi" a 0,3–0,4 mm.
- Usa LED bianco caldo.

## Installazione su Windows

Scarica `Installa_Generatore_litofanie_x.y.exe` dalle [Release](https://github.com/Screemerss/generatore-litofanie/releases/latest) e avvialo.
Si installa solo per il tuo utente (non servono permessi da amministratore) e crea l'icona sul desktop.
Serve Windows 10 o 11 con Microsoft Edge WebView2 (già presente in Windows 11).

> Il programma non è firmato digitalmente, quindi Windows SmartScreen può mostrare un avviso: clicca **Ulteriori informazioni → Esegui comunque**.

## Compilare dai sorgenti

```powershell
pip install pywebview pyinstaller
python litofanie.py                      # avvia il programma
python -m PyInstaller --noconfirm litofanie.spec
& "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
```

La parte web è un solo file, `index.html`: funziona anche aprendolo da un server locale (`python -m http.server`).

## Sostieni il progetto

Il Generatore di litofanie è gratis. Se ti è utile, puoi offrirmi un caffè: mi aiuta a continuare ad aggiungere forme e funzioni.

[![Sostienimi su Ko-fi](https://img.shields.io/badge/Ko--fi-Offrimi%20un%20caff%C3%A8-FF5E5B?logo=ko-fi&logoColor=white&style=for-the-badge)](https://ko-fi.com/screemerss)

---

### English

**Lithophane generator**: turn photos into 3D-printable lithophanes (16 shapes including hearts, stars, balloons, birthday cake, numbers, jigsaw puzzle and cylinder lamp), with a matching LED light box or base. Multiple photos laid out freely (auto, side by side / carousel around the lamp, stacked or a custom grid, drag to reorder, per-photo zoom, position and width) or one per puzzle piece, send to the slicer of your choice (OrcaSlicer, Bambu Studio, Creality Print, Cura, PrusaSlicer…), fast/normal/detailed print modes, watertight STL export. Interface in English and Italian (switch with the IT/EN button). [Try it in your browser](https://screemerss.github.io/generatore-litofanie/) or download the Windows installer from Releases.

Licenza: [MIT](LICENSE) · Componenti di terze parti: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
