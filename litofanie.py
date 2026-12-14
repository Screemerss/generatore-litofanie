"""Generatore di litofanie: avvio desktop (finestra propria con WebView2)."""
import base64
import json
import os
import subprocess
import sys
import webbrowser

import webview

NOME = "Generatore di litofanie"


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

    def apri_orca(self, percorso, parte, qualita):
        """Installa il profilo di stampa giusto in OrcaSlicer e apre l'STL. Restituisce un messaggio."""
        if not os.path.exists(ORCA):
            return "OrcaSlicer non trovato in " + ORCA
        chiave = "alloggiamento" if parte == "b" else (qualita if qualita in PROFILI else "normale")
        nome = installa_profilo(chiave)
        subprocess.Popen([ORCA, os.path.normpath(percorso)], close_fds=True)
        return f"Aperto in OrcaSlicer. Scegli il profilo processo \u00ab{nome}\u00bb."


# ---------------------------------------------------------------- profili OrcaSlicer (Ender-3 V3 SE)
ORCA = "C:/Program Files/OrcaSlicer/orca-slicer.exe"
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


def main():
    dati = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Generatore di litofanie")
    os.makedirs(dati, exist_ok=True)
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
    webview.start(http_server=True, private_mode=False, storage_path=dati, icon=risorsa("icona.ico"))


if __name__ == "__main__":
    main()
