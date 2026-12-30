#ifndef AppVersion
  #define AppVersion "1.3.0"
#endif

[Setup]
AppId={{5E6F26B4-9D3A-4C0B-9E2F-2A7B5C1D8F43}
AppName=PurrTempo
AppVersion={#AppVersion}
AppVerName=PurrTempo {#AppVersion}
AppPublisher=PurrTempo
AppPublisherURL=https://sciencebanda09.github.io/PurrTempo/
AppSupportURL=https://github.com/sciencebanda09/PurrTempo/issues
AppUpdatesURL=https://github.com/sciencebanda09/PurrTempo/releases/latest
AppComments=Focus with a tiny desktop cat.
DefaultDirName={autopf}\PurrTempo
DefaultGroupName=PurrTempo
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\dist
OutputBaseFilename=PurrTempo-Setup
SetupIconFile=..\extension\icons\icon.ico
UninstallDisplayIcon={app}\PurrTempo.exe
UninstallDisplayName=PurrTempo
LicenseFile=..\LICENSE
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
VersionInfoVersion={#AppVersion}.0
VersionInfoProductVersion={#AppVersion}.0
VersionInfoCompany=PurrTempo
VersionInfoProductName=PurrTempo
VersionInfoDescription=PurrTempo Setup

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\dist\PurrTempo\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\PurrTempo"; Filename: "{app}\PurrTempo.exe"; WorkingDir: "{app}"; Comment: "Focus with a tiny desktop cat"
Name: "{autodesktop}\PurrTempo"; Filename: "{app}\PurrTempo.exe"; WorkingDir: "{app}"; Comment: "Focus with a tiny desktop cat"; Tasks: desktopicon

[Run]
Filename: "{app}\PurrTempo.exe"; Description: "{cm:LaunchProgram,PurrTempo}"; Flags: nowait postinstall skipifsilent
