[Setup]
AppName=ProjectSync
AppVersion=1.0
DefaultDirName={pf}\ProjectSync
DefaultGroupName=ProjectSync
OutputDir=output
OutputBaseFilename=ProjectSync_Installer
UninstallDisplayIcon={app}\ProjectSync.exe
PrivilegesRequired=admin

[Files]
; The frozen PyInstaller EXE
Source: "dist\ProjectSync.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\ProjectSync"; Filename: "{app}\ProjectSync.exe"
Name: "{commondesktop}\ProjectSync"; Filename: "{app}\ProjectSync.exe"

[Registry]
; Add right-click background context menu
Root: HKCR; Subkey: "Directory\Background\shell\AddCustomProperties"; ValueType: string; ValueName: ""; ValueData: "Sync Project Properties from YAML"; Flags: uninsdeletekey
Root: HKCR; Subkey: "Directory\Background\shell\AddCustomProperties\command"; ValueType: string; ValueName: ""; ValueData: """{app}\ProjectSync.exe"" ""%V"""; Flags: uninsdeletekey

[Run]
; Optional: auto-run after install
Filename: "{app}\ProjectSync.exe"; Description: "Launch ProjectSync"; Flags: nowait postinstall skipifsilent
