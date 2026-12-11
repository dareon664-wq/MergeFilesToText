#define AppName "Merge Files to Text"
[Setup]
AppId=MergeFilesToText
AppName={#AppName}
AppVersion=1.0.0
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
[Files]
Source: "dist\MergeFilesToText\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
[Tasks]
Name: foldermenu; Description: "Add to folder right-click menu"; GroupDescription: "Windows Explorer integration:"
Name: backgroundmenu; Description: "Add to directory background right-click menu"; GroupDescription: "Windows Explorer integration:"
[Registry]
Root: HKCU; Subkey: "Software\Classes\Directory\shell\CombineSourceFiles"; ValueType: string; ValueData: "Merge Files to Text"; Flags: uninsdeletekey; Tasks: foldermenu
Root: HKCU; Subkey: "Software\Classes\Directory\shell\CombineSourceFiles\command"; ValueType: string; ValueData: """{app}\MergeFilesToText.exe"" --target ""%1"""; Tasks: foldermenu
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\CombineSourceFiles"; ValueType: string; ValueData: "Merge Files to Text"; Flags: uninsdeletekey; Tasks: backgroundmenu
Root: HKCU; Subkey: "Software\Classes\Directory\Background\shell\CombineSourceFiles\command"; ValueType: string; ValueData: """{app}\MergeFilesToText.exe"" --target ""%V"""; Tasks: backgroundmenu
[Code]
procedure InitializeWizard;
begin
  WizardForm.Color := $001C1511;
  WizardForm.MainPanel.Color := $00231A15;
  WizardForm.MainPanel.ParentBackground := False;
  WizardForm.Font.Color := $00F5ECE6;
  WizardForm.PageNameLabel.Font.Color := $00FAF6F3;
  WizardForm.PageDescriptionLabel.Font.Color := $009C897D;
end;
