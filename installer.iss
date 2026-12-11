#define AppName "Merge Files to Text"
[Setup]
AppId=MergeFilesToText
AppName={#AppName}
AppVersion=1.0.2
DefaultDirName={localappdata}\Programs\MergeFilesToText
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=release
OutputBaseFilename=MergeFilesToText-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\MergeFilesToText.exe
CloseApplications=yes
RestartApplications=no
DisableStartupPrompt=yes
UsePreviousAppDir=yes
[Files]
Source: "dist\MergeFilesToText\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
[Registry]
Root: HKCU; Subkey: "Software\Classes\Directory\shell\CombineSourceFiles"; ValueType: string; ValueData: "Merge Files to Text"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Classes\Directory\shell\CombineSourceFiles\command"; ValueType: string; ValueData: """{app}\MergeFilesToText.exe"" --target ""%1"""
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\CombineSourceFiles"; ValueType: string; ValueData: "Merge Files to Text"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\CombineSourceFiles\command"; ValueType: string; ValueData: """{app}\MergeFilesToText.exe"" --target ""%V"""
