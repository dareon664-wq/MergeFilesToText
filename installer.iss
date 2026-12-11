#define AppName "Merge Files to Text"
[Setup]
AppId=MergeFilesToText
AppName={#AppName}
AppVersion=1.0.3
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

Root: HKCU; Subkey: "Software\MergeFilesToText"; Flags: uninsdeletekey
[Icons]
Name: "{userprograms}\Merge Files to Text"; Filename: "{app}\MergeFilesToText.exe"
Name: "{userprograms}\Uninstall Merge Files to Text"; Filename: "{uninstallexe}"
[Run]
Filename: "{app}\MergeFilesToText.exe"; Flags: nowait skipifsilent; Check: IsFresh
[Code]
var
  Fresh: Boolean;
function IsFresh: Boolean;
begin
  Result := Fresh;
end;
function InitializeSetup(): Boolean;
var
  Version, Location, Uninstaller: String;
  Choice, ResultCode: Integer;
begin
  Result := True;
  Fresh := not RegQueryStringValue(HKCU, 'Software\Microsoft\Windows\CurrentVersion\Uninstall\MergeFilesToText_is1', 'DisplayVersion', Version);
  if Fresh or WizardSilent then exit;
  Choice := MsgBox('Installed version: ' + Version + #13#10 + #13#10 +
    'Yes: Reinstall or update' + #13#10 + 'No: Uninstall' + #13#10 + 'Cancel: Exit setup',
    mbConfirmation, MB_YESNOCANCEL);
  if Choice = IDYES then begin
    if CompareStr(Version, '1.0.3') > 0 then begin
      MsgBox('A newer version is installed. Uninstall it first if you intend to downgrade.', mbInformation, MB_OK);
      Result := False;
    end;
  end else begin
    Result := False;
    if Choice = IDNO then begin
      if RegQueryStringValue(HKCU, 'Software\Microsoft\Windows\CurrentVersion\Uninstall\MergeFilesToText_is1', 'InstallLocation', Location) then begin
        Uninstaller := AddBackslash(Location) + 'unins000.exe';
        if not Exec(Uninstaller, '', Location, SW_SHOWNORMAL, ewWaitUntilTerminated, ResultCode) then
          MsgBox('Unable to start the uninstaller. Use Windows Settings instead.', mbError, MB_OK);
      end;
    end;
  end;
end;
