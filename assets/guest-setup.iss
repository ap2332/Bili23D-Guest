; Independent unsigned installer for the Guest fork.
#ifndef GuestVersion
#define GuestVersion "2.22.2"
#endif
#ifndef GuestRelease
#define GuestRelease "2.22.2-guest.1"
#endif
#define GuestName "2332's Bili23D Guest"

[Setup]
AppId={{5AF7AD0F-DF01-42F3-88EE-6E9B350961E2}
AppName={#GuestName}
AppVersion={#GuestVersion}
AppVerName={#GuestName} {#GuestRelease}
AppPublisher=ap2332
AppPublisherURL=https://github.com/ap2332/Bili23-Downloader
AppSupportURL=https://github.com/ap2332/Bili23-Downloader
AppUpdatesURL=https://github.com/ap2332/Bili23-Downloader/releases
AppCopyright=Copyright (C) 2022-2026 Scott Sloan; fork contributions by ap2332
DefaultDirName={localappdata}\Programs\Bili23D Guest
DefaultGroupName=Bili23D Guest
UninstallDisplayIcon={app}\Bili23.exe
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
LicenseFile=..\LICENSE.md
OutputDir=..\artifacts
OutputBaseFilename=Bili23D-Guest_{#GuestRelease}_windows_x64_setup
SolidCompression=yes
WizardStyle=modern

[Files]
Source: "..\Bili23D-Guest\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\Bili23D Guest"; Filename: "{app}\Bili23.exe"; WorkingDir: "{app}"

[Run]
Filename: "{app}\Bili23.exe"; Description: "Launch Bili23D Guest"; Flags: nowait postinstall skipifsilent
