# Merge Files to Text

A Windows utility for merging selected source files into one organized text document.

## Download

[Download the Windows installer](https://github.com/dareon664-wq/MergeFilesToText/releases/latest) (available after the Windows build succeeds).

1. Download and run `MergeFilesToText-Setup.exe`.
2. Choose the installation location and click Install. Both Explorer menus are registered automatically.
3. Right-click a folder or directory background and choose **Merge Files to Text** (on Windows 11, check **Show more options**).
4. Select files, enter a new output filename and click Merge.

Python is bundled. No administrator privileges or internet connection are normally required to install or run. The installer is unsigned and may trigger SmartScreen.

## Uninstall

Click the bottom-left settings gear and choose **Complete Uninstall**, or uninstall through Windows Settings > Apps. The uninstaller removes installed application files and both Explorer registry entries. Original projects, merged documents and the downloaded installer are retained. Close other instances before uninstalling.

Source-mode users can remove Explorer registration from the settings dialog; their source files are not deleted.

## Build

On Windows, install Python 3.12 and Inno Setup 6, then run:

```powershell
python -m pip install PySide6==6.8.3 pyinstaller==6.12.0
python -m PyInstaller --noconfirm --clean --windowed --name MergeFilesToText merge_files_ui.py
& "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe" installer.iss
python -m PyInstaller --noconfirm --clean --onefile --windowed --name MergeFilesToText-Setup --distpath release --add-data "release/install-engine.exe:." setup_ui.py
```

Distribute only `release/MergeFilesToText-Setup.exe`. The internal install-engine.exe is bundled inside it and is not a separate download. GitHub Actions builds and publishes it automatically.

## Test checklist

- Install as a standard Windows user; test both Explorer context menu entries.
- Merge selected files and confirm existing output is protected.
- Open settings using the bottom-left gear.
- Uninstall and verify the application directory and Explorer registry entries are removed.
- Reinstall using the same downloaded installer.
