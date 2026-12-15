; Installatore del Generatore di litofanie (Inno Setup 6)
#define NomeApp "Generatore di litofanie"
#define VersioneApp "1.5.1"

[Setup]
AppId={{9C4A7E21-5B3D-4F6A-8E12-4170FA41E001}
AppName={#NomeApp}
AppVersion={#VersioneApp}
AppPublisher=screemerssoftware
AppPublisherURL=https://github.com/Screemerss/generatore-litofanie
AppSupportURL=https://github.com/Screemerss/generatore-litofanie/issues
LicenseFile=LICENSE
DefaultDirName={localappdata}\Programs\{#NomeApp}
DefaultGroupName={#NomeApp}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=installer
OutputBaseFilename=Installa_Generatore_litofanie_{#VersioneApp}
SetupIconFile=icona.ico
UninstallDisplayIcon={app}\{#NomeApp}.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "italian"; MessagesFile: "compiler:Languages\Italian.isl"

[Tasks]
Name: "desktopicon"; Description: "Crea un'icona sul desktop"; GroupDescription: "Icone aggiuntive:"

[Files]
Source: "dist\{#NomeApp}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#NomeApp}"; Filename: "{app}\{#NomeApp}.exe"
Name: "{group}\Disinstalla {#NomeApp}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#NomeApp}"; Filename: "{app}\{#NomeApp}.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\{#NomeApp}.exe"; Description: "Avvia {#NomeApp}"; Flags: nowait postinstall skipifsilent
