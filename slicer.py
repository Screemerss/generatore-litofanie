"""Trova gli slicer installati, ricorda quello scelto e apre gli STL.

Modulo condiviso tra Generatore di litofanie e Immagine in STL.
"""
import glob
import json
import os
import subprocess

# nome mostrato, percorsi relativi (con * per le versioni) sotto Program Files / Programs
NOTI = [
    ("OrcaSlicer", ["OrcaSlicer/orca-slicer.exe"]),
    ("Bambu Studio", ["Bambu Studio/bambu-studio.exe"]),
    ("Creality Print", ["Creality/Creality Print*/CrealityPrint.exe", "Creality Print*/CrealityPrint.exe",
                        "Creality Print*/Creative3D.exe"]),
    ("UltiMaker Cura", ["UltiMaker Cura*/UltiMaker-Cura.exe", "Ultimaker Cura*/Cura.exe"]),
    ("PrusaSlicer", ["Prusa3D/PrusaSlicer/prusa-slicer.exe", "PrusaSlicer*/prusa-slicer.exe"]),
    ("SuperSlicer", ["SuperSlicer*/superslicer.exe"]),
    ("ElegooSlicer", ["ElegooSlicer/elegoo-slicer.exe"]),
    ("Anycubic Slicer Next", ["AnycubicSlicerNext/AnycubicSlicerNext.exe", "Anycubic Slicer Next/*.exe"]),
    ("FlashPrint", ["FlashForge/FlashPrint*/FlashPrint.exe"]),
    ("ideaMaker", ["ideaMaker/ideaMaker.exe"]),
    ("Simplify3D", ["Simplify3D*/Simplify3D.exe"]),
]
_ESCLUSI = ("uninstall", "unins", "update", "vcredist", "crash", "dump", "thumb", "curl", "engine")


def _radici():
    r = [os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramW6432"),
         os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs")]
    out = []
    for x in r:
        if x and os.path.isdir(x) and os.path.normcase(x) not in [os.path.normcase(y) for y in out]:
            out.append(x)
    return out


def _versione(p):
    """Chiave per mettere prima la versione più recente (es. 'Creality Print 7.2' prima di '4.3')."""
    import re
    return [int(n) for n in re.findall(r"\d+", os.path.dirname(p))] or [0]


def trova():
    """Elenco [{nome, exe}] degli slicer installati, uno per versione."""
    trovati, visti = [], set()
    for nome, modelli in NOTI:
        cand = []
        for radice in _radici():
            for m in modelli:
                for p in glob.glob(os.path.join(radice, m)):
                    b = os.path.basename(p).lower()
                    if os.path.isfile(p) and not any(e in b for e in _ESCLUSI):
                        cand.append(os.path.normpath(p))
        for p in sorted(set(cand), key=_versione, reverse=True):
            if os.path.normcase(p) in visti:
                continue
            visti.add(os.path.normcase(p))
            cartella = os.path.basename(os.path.dirname(p))
            ver = cartella.replace(nome, "").strip() if cartella.lower().startswith(nome.split()[0].lower()) else ""
            ver = "".join(c for c in ver if c.isdigit() or c == ".")
            trovati.append({"nome": f"{nome} {ver}".strip() if len(cand) > 1 or ver else nome, "exe": p})
    return trovati


def nome_di(exe):
    for s in trova():
        if os.path.normcase(s["exe"]) == os.path.normcase(exe):
            return s["nome"]
    return os.path.splitext(os.path.basename(exe))[0]


def e_orca(exe):
    return os.path.basename(exe).lower() == "orca-slicer.exe"


class Preferenze:
    """Slicer scelto e programmi aggiunti a mano, salvati in un file JSON."""

    def __init__(self, cartella):
        self.file = os.path.join(cartella, "slicer.json")
        try:
            with open(self.file, encoding="utf-8") as f:
                self.d = json.load(f)
        except (OSError, ValueError):
            self.d = {}
        self.d.setdefault("scelto", "")
        self.d.setdefault("extra", [])

    def salva(self):
        os.makedirs(os.path.dirname(self.file), exist_ok=True)
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(self.d, f, indent=2, ensure_ascii=False)

    def elenco(self):
        lista = trova()
        noti = {os.path.normcase(s["exe"]) for s in lista}
        for p in self.d["extra"]:
            if os.path.isfile(p) and os.path.normcase(p) not in noti:
                lista.append({"nome": os.path.splitext(os.path.basename(p))[0], "exe": p})
        scelto = self.d["scelto"]
        if not scelto or not os.path.isfile(scelto):
            orca = [s["exe"] for s in lista if e_orca(s["exe"])]
            scelto = orca[0] if orca else (lista[0]["exe"] if lista else "")
        return {"lista": lista, "scelto": scelto}

    def scegli(self, exe):
        if exe and os.path.isfile(exe):
            self.d["scelto"] = os.path.normpath(exe)
            self.salva()
        return self.elenco()

    def aggiungi(self, exe):
        exe = os.path.normpath(exe)
        if exe.lower().endswith(".exe") and os.path.isfile(exe):
            if exe not in self.d["extra"]:
                self.d["extra"].append(exe)
            self.d["scelto"] = exe
            self.salva()
        return self.elenco()


def apri(exe, percorsi):
    """Apre uno o più file nello slicer indicato."""
    if not exe or not os.path.isfile(exe):
        raise FileNotFoundError(exe or "nessuno slicer")
    if isinstance(percorsi, str):
        percorsi = [percorsi]
    subprocess.Popen([exe] + [os.path.normpath(p) for p in percorsi], close_fds=True,
                     cwd=os.path.dirname(exe))
