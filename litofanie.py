"""Generatore di litofanie: avvio desktop (finestra propria con WebView2)."""
import base64
import json
import os
import subprocess
import sys
import webbrowser

import webview

import slicer

NOME = "Generatore di litofanie"
DATI = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), NOME)
PREF = slicer.Preferenze(DATI)


def risorsa(*parti):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, *parti)


def cartella_utente():
    p = os.path.join(os.path.expanduser("~"), "Litofanie")
    os.makedirs(p, exist_ok=True)
    return p


class Api:
    """Funzioni chiamate dalla pagina (window.pywebview.api)."""

    def scegli_file(self, nome):
        finestra = webview.windows[0]
        r = finestra.create_file_dialog(
            webview.SAVE_DIALOG,
            directory=cartella_utente(),
            save_filename=nome,
            file_types=("File STL (*.stl)",),
        )
        if not r:
            return None
        percorso = r if isinstance(r, str) else r[0]
        if not percorso.lower().endswith(".stl"):
            percorso += ".stl"
        open(percorso, "wb").close()
        return percorso

    def scrivi_blocco(self, percorso, dati_b64):
        with open(percorso, "ab") as f:
            f.write(base64.b64decode(dati_b64))
        return True

    def mostra_file(self, percorso):
        subprocess.Popen(["explorer", "/select,", os.path.normpath(percorso)])
        return True

    def apri_link(self, url):
        if isinstance(url, str) and url.startswith("https://ko-fi.com/"):
            webbrowser.open(url)
        return True

    # ---- slicer
    def elenca_slicer(self):
        return PREF.elenco()

    def imposta_slicer(self, exe):
        return PREF.scegli(exe)

    def aggiungi_slicer(self):
        """Finestra per scegliere a mano il programma .exe di uno slicer non riconosciuto."""
        r = webview.windows[0].create_file_dialog(
            webview.OPEN_DIALOG, directory=os.environ.get("ProgramFiles", "C:/"),
            file_types=("Programmi (*.exe)",))
        if r:
            return PREF.aggiungi(r if isinstance(r, str) else r[0])
        return PREF.elenco()

    def percorso_auto(self, nome):
        """File nella cartella Litofanie, senza chiedere nulla (per "Invia allo slicer")."""
        percorso = os.path.join(cartella_utente(), os.path.basename(nome))
        open(percorso, "wb").close()
        return percorso

    def invia_slicer(self, percorso, exe, parte, qualita, en=False):
        """Apre l'STL nello slicer scelto; con OrcaSlicer installa anche il profilo giusto."""
        exe = exe or PREF.elenco()["scelto"]
        if not exe or not os.path.isfile(exe):
            return "Slicer not found: choose it from the list." if en else "Slicer non trovato: sceglilo dall'elenco."
        PREF.scegli(exe)
        nome = slicer.nome_di(exe)
        consiglio = ""
        if slicer.e_orca(exe):
            chiave = "alloggiamento" if parte == "b" else (qualita if qualita in PROFILI else "normale")
            prof = installa_profilo(chiave)
            consiglio = (f" Pick the process profile \u00ab{prof}\u00bb." if en
                         else f" Scegli il profilo processo \u00ab{prof}\u00bb.")
        else:
            consiglio = (" Panel: 100% infill, 3 or more walls." if en and parte != "b"
                         else " Housing: 15% infill, 0.20 mm layers." if en
                         else " Pannello: riempimento 100%, pareti 3 o più." if parte != "b"
                         else " Alloggiamento: riempimento 15%, layer 0,20 mm.")
        try:
            slicer.apri(exe, percorso)
        except OSError as e:
            return ("Could not open " if en else "Non riesco ad aprire ") + nome + f" ({e})"
        return ("Opened in " if en else "Aperto in ") + nome + "." + consiglio

    def apri_orca(self, percorso, parte, qualita):
        """Compatibilit\u00e0 con le versioni precedenti della pagina."""
        return self.invia_slicer(percorso, None, parte, qualita)


# ---------------------------------------------------------------- profili OrcaSlicer (Ender-3 V3 SE)
CARTELLA_PROFILI = os.path.join(os.environ.get("APPDATA", ""), "OrcaSlicer", "user", "default", "process")
_COMUNI = {
    "initial_layer_print_height": "0.2", "seam_position": "aligned", "enable_support": "0",
    "initial_layer_speed": ["35"], "initial_layer_infill_speed": ["35"], "travel_speed": ["250"],
    "default_acceleration": ["2500"], "outer_wall_acceleration": ["1500"], "inner_wall_acceleration": ["2500"],
    "sparse_infill_acceleration": ["2500"], "internal_solid_infill_acceleration": ["2500"],
    "top_surface_acceleration": ["1500"], "travel_acceleration": ["2500"], "initial_layer_acceleration": ["500"],
}
_PIENO = {"sparse_infill_density": "100%", "sparse_infill_pattern": "zig-zag", "brim_type": "outer_only",
          "brim_width": "5", "top_shell_layers": "3", "bottom_shell_layers": "3"}
PROFILI = {
    "veloce": {"layer_height": "0.2", "wall_loops": "3", "outer_wall_speed": ["100"], "inner_wall_speed": ["150"],
               "sparse_infill_speed": ["160"], "internal_solid_infill_speed": ["150"], "top_surface_speed": ["100"], **_PIENO},
    "normale": {"layer_height": "0.16", "wall_loops": "4", "outer_wall_speed": ["60"], "inner_wall_speed": ["100"],
                "sparse_infill_speed": ["100"], "internal_solid_infill_speed": ["100"], "top_surface_speed": ["60"], **_PIENO},
    "dettagliata": {"layer_height": "0.12", "wall_loops": "5", "outer_wall_speed": ["40"], "inner_wall_speed": ["70"],
                    "sparse_infill_speed": ["70"], "internal_solid_infill_speed": ["70"], "top_surface_speed": ["40"], **_PIENO},
    "alloggiamento": {"layer_height": "0.2", "wall_loops": "3", "top_shell_layers": "4", "bottom_shell_layers": "3",
                      "sparse_infill_density": "15%", "sparse_infill_pattern": "gyroid", "brim_type": "no_brim",
                      "outer_wall_speed": ["100"], "inner_wall_speed": ["150"], "sparse_infill_speed": ["180"],
                      "internal_solid_infill_speed": ["150"], "top_surface_speed": ["80"]},
}


def installa_profilo(chiave):
    nome = f"Litofanie - {chiave} Ender-3 V3 SE"
    dati = {"from": "User", "inherits": "0.20mm Standard @Creality Ender3V3SE 0.4", "name": nome,
            "print_settings_id": nome, "version": "2.3.2.87",
            "compatible_printers": ["Creality Ender-3 V3 SE 0.4 nozzle", "Claude Ender-3 V3 SE Cambio colore"],
            **_COMUNI, **PROFILI[chiave]}
    os.makedirs(CARTELLA_PROFILI, exist_ok=True)
    with open(os.path.join(CARTELLA_PROFILI, nome + ".json"), "w", encoding="utf-8") as f:
        json.dump(dati, f, indent=4, ensure_ascii=False)
    info = os.path.join(CARTELLA_PROFILI, nome + ".info")
    if not os.path.exists(info):
        with open(info, "w", encoding="utf-8") as f:
            f.write("sync_info = create\nuser_id = \nsetting_id = \nbase_id = \nupdated_time = 0\n")
    return nome


def svuota_cache():
    """La finestra usa sempre lo stesso indirizzo locale: senza questo WebView2 mostra
    la pagina della versione precedente dopo un aggiornamento. Le impostazioni
    (Local Storage) restano."""
    import shutil
    base = os.path.join(DATI, "EBWebView", "Default")
    for nome in ("Cache", "Code Cache", "GPUCache", "Service Worker"):
        shutil.rmtree(os.path.join(base, nome), ignore_errors=True)


def main():
    os.makedirs(DATI, exist_ok=True)
    svuota_cache()
    webview.create_window(
        NOME,
        url=risorsa("web", "index.html") if getattr(sys, "frozen", False) else risorsa("index.html"),
        js_api=Api(),
        width=1320,
        height=860,
        min_size=(760, 560),
        maximized=True,
        background_color="#202328",
    )
    webview.start(http_server=True, private_mode=False, storage_path=DATI, icon=risorsa("icona.ico"))


if __name__ == "__main__":
    main()
