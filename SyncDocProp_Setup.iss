[Setup]
AppName=SyncDocProp
AppVersion=1.0
DefaultDirName={pf}\SyncDocProp
DefaultGroupName=SyncDocProp
OutputDir=output
OutputBaseFilename=SyncDocProp_Installer
UninstallDisplayIcon={app}\SyncDocProp.exe
PrivilegesRequired=admin

[Files]
; The frozen PyInstaller EXE
Source: "dist\SyncDocProp.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\SyncDocProp"; Filename: "{app}\SyncDocProp.exe"
Name: "{commondesktop}\SyncDocProp"; Filename: "{app}\SyncDocProp.exe"

[Registry]
; Add right-click background context menu
Root: HKCR; Subkey: "Directory\Background\shell\AddCustomProperties"; ValueType: string; ValueName: ""; ValueData: "Sync Project Properties from YAML"; Flags: uninsdeletekey
Root: HKCR; Subkey: "Directory\Background\shell\AddCustomProperties\command"; ValueType: string; ValueName: ""; ValueData: """{app}\SyncDocProp.exe"" ""%V"""; Flags: uninsdeletekey

[Run]
; Optional: auto-run after install
Filename: "{app}\SyncDocProp.exe"; Description: "Launch SyncDocProp"; Flags: nowait postinstall skipifsilent
