# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

w_datas, w_bins, w_hidden = collect_all('webview')

a = Analysis(
    ['litofanie.py'],
    pathex=[],
    binaries=w_bins,
    datas=[('index.html', 'web'), ('lib', 'web/lib'), ('icona.ico', '.'), ('icona.png', '.')] + w_datas,
    hiddenimports=w_hidden + ['clr'],
    excludes=['numpy', 'PIL', 'trimesh', 'scipy', 'matplotlib', 'pandas', 'tkinter'],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='Generatore di litofanie', debug=False,
          console=False, icon='icona.ico', version=None, upx=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name='Generatore di litofanie')
