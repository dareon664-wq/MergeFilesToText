<div align="center">

<h1>Merge Files to Text</h1>

<img src="docs/usage.svg" alt="Three illustrated steps: right-click a folder, choose your files, create your document" width="960">

<sub>Illustrated walkthrough · Local processing · Four output formats</sub>

<br>

[![Download for Windows](https://img.shields.io/badge/DOWNLOAD%20FOR%20WINDOWS-ED793B?style=for-the-badge&logo=windows&logoColor=24241f)](https://github.com/dareon664-wq/MergeFilesToText/releases/latest/download/MergeFilesToText-Setup.exe)

[![Latest release](https://img.shields.io/github/v/release/dareon664-wq/MergeFilesToText?style=flat-square&color=ed793b)](https://github.com/dareon664-wq/MergeFilesToText/releases/latest)
[![Windows build](https://github.com/dareon664-wq/MergeFilesToText/actions/workflows/windows.yml/badge.svg)](https://github.com/dareon664-wq/MergeFilesToText/actions/workflows/windows.yml)
![Offline](https://img.shields.io/badge/Processing-Local-87976b?style=flat-square)
![Python included](https://img.shields.io/badge/Python-Included-535647?style=flat-square)

**Turn an entire project into a single, structured text file — directly from Windows Explorer.**

[Installation](#installation) · [How to use](#how-to-use) · [Features](#features) · [Uninstall](#uninstall) · [Build from source](#build-from-source)

</div>

---

## Why Merge Files to Text?

Sharing a codebase with an AI assistant, documenting a project, or reviewing multiple source files shouldn't require copying and pasting every file individually.

Merge Files to Text lets you select exactly what you need and combine it into one readable document, complete with relative paths, filenames and a file index.

## Installation

1. **[Download MergeFilesToText-Setup.exe](https://github.com/dareon664-wq/MergeFilesToText/releases/latest/download/MergeFilesToText-Setup.exe)** from GitHub Releases.
2. Open the installer and choose your installation directory.
3. Follow the standard Windows setup wizard, click **Install**, then **Finish**.

Both Windows Explorer context menu entries are registered automatically. A fresh installation opens the welcome window; you can also open it from the Start menu to browse, paste or drop a folder.

| Requirement | Details |
| :--- | :--- |
| Operating system | Windows (64-bit installer) |
| Python installation | Not required |
| Administrator privileges | Not normally required |
| Internet connection | Only needed to download the installer |
| Default location | `%LOCALAPPDATA%\Programs\MergeFilesToText` |

> [!NOTE]
> The installer is unsigned and may trigger Windows SmartScreen. Download only from this repository's official Releases page.

## How to use

### 01 — Open from File Explorer

Right-click any folder, or open the folder and right-click empty space inside it. Choose **Merge Files to Text**.

> [!TIP]
> On Windows 11, you may need to select **Show more options** first.

### 02 — Select what to include

The application scans your folder and displays supported files in an expandable directory tree. All eligible files are initially selected. Uncheck individual files or entire folders to exclude them, or use **Select All** and **Clear All**.

### 03 — Name it and merge

Enter your preferred output filename, select TXT, MD, XML or JSON using the format buttons, and click **Merge**. Plain text (TXT) is the default. The directory tree switches to the full-width preview without resizing the window. Use Back after completion to restore your selections. Watch the bounded live preview, processed file count, output size and speed as your document is created. Cancel safely if needed; the preview shows only recent text, while the saved document contains the complete output. The default output is `MERGED_FolderName.txt` in the selected folder.

Your new text document can now be attached to an AI conversation, shared with another developer, or saved for reference.

## Output formats

| Format | Structure |
| --- | --- |
| Markdown | File headings and language-specific fenced code |
| TXT (default) | Original-style directory and file separators |
| XML | Escaped file elements with relative paths |
| JSON | Project metadata and file objects |

All formats use a selected-path index and preserve decoded source text, including indentation and line endings. UTF-8 and BOM-marked UTF-16/UTF-32 are supported; invalid encodings are reported instead of silently replacing characters. XML rejects characters that XML 1.0 cannot represent; choose TXT or JSON for those files. Token counts are approximate, calculated locally from file sizes, not a model-specific tokenizer.

## Industrial interface

The redesigned interface uses an olive-green instrument display, burnt-orange controls, physical format buttons and a segmented progress meter. After merging, the output report shows the actual UTF-8 size, line count, character count, elapsed time and an approximate token count. Statistics include document formatting and are displayed in the interface, not inserted into the merged source content.

## Features

| | |
| :--- | :--- |
| **Explorer integration** | Launch from a folder or its background without opening a separate application first. |
| **Recursive file discovery** | Browse supported files throughout nested directories. |
| **Selective merging** | Include or exclude files and folders with checkboxes. |
| **Live preview** | Watch the combined text appear during the merge. |
| **Structured output** | Relative file paths and directory labels keep the source context readable. |
| **Automatic filtering** | Skips common dependency and build folders, unsupported extensions and files above 2 MiB. |
| **Local processing** | No AI API, account or internet connection required to merge files. |
| **Overwrite protection** | Recognized merged documents are automatically replaced after a successful merge; other existing files are protected. |
| **Complete uninstall** | Remove the installed application and Explorer integration from Settings. |

### Example output

<details open>
<summary><b>View a sample merged text file</b></summary>

```text
================================================================================
FILES
================================================================================
README.md
src/main.py
src/utils.py

================================================================================
DIRECTORY: .
FILE:      README.md
================================================================================
# My Project

================================================================================
DIRECTORY: src
FILE:      src/main.py
================================================================================
from utils import greet
print(greet())

================================================================================
DIRECTORY: src
FILE:      src/utils.py
================================================================================
def greet():
    return "Hello, world!"
```

</details>

<details>
<summary><b>Supported files and automatic exclusions</b></summary>

| Category | Examples |
| :--- | :--- |
| Programming | Python, JavaScript, TypeScript, C#, SQL |
| Web | HTML, CSS, SCSS, JSX, TSX, Razor |
| Configuration | JSON, XML, YAML, TOML, INI |
| Scripts | PowerShell, shell, batch |
| Documents and project files | TXT, Markdown, CSV, solution and project files |

Automatically excluded directories include `.git`, `.vs`, `node_modules`, `dist`, `build`, `bin`, `obj`, `TestResults`, `.venv` and `venv`.

Files larger than 2 MiB and generated `MERGED_*` documents in supported output formats are skipped. Source directories named `packages` are no longer excluded automatically.

</details>

> [!IMPORTANT]
> Review your selections before sharing the merged document. Configuration and source files may contain API keys, credentials or other private information. The application does not automatically redact secrets.

## Uninstall

Open Merge Files to Text, click the **⚙ Settings** button in the bottom-left corner and choose **Complete Uninstall**. Confirm the removal. You can also uninstall from Windows Settings → Apps, the Start menu uninstall shortcut, or by running the downloaded setup EXE again.

The uninstaller removes the installed application, bundled dependencies, both context menu entries and its installed-app registration. Close other instances before uninstalling.

Your original project files, merged documents and downloaded installer are retained. To reinstall, simply run the downloaded EXE again. Source-mode users can remove context menu registration from Settings without deleting their source files.

## Build from source

<details>
<summary><b>Developer instructions</b></summary>

On Windows, install Python 3.12 and Inno Setup 6. From the repository root:

```powershell
python -m pip install PySide6==6.8.3 pyinstaller==6.12.0
python -m PyInstaller --noconfirm --clean --windowed --name MergeFilesToText merge_files_ui.py
& "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe" installer.iss
```

Distribute only `release/MergeFilesToText-Setup.exe`. The standard Inno Setup wizard is the installer; no separate custom UI is bundled.

| File | Purpose |
| :--- | :--- |
| [merge_files_ui.py](merge_files_ui.py) | Main application and merge logic |
| [installer.iss](installer.iss) | Installation and uninstallation engine |
| [Windows workflow](.github/workflows/windows.yml) | Automated Windows builds and releases |

### Test checklist

- Install as a standard user and check both Explorer context menus.
- Merge selected files and verify automatic replacement of merged documents and protection of other files.
- Open Settings from the bottom-left gear.
- Uninstall and verify file and registry cleanup.
- Reinstall from the same downloaded EXE.

</details>

---

<div align="center">

**Less copying. More building.**

[Download](https://github.com/dareon664-wq/MergeFilesToText/releases/latest) · [Report an issue](https://github.com/dareon664-wq/MergeFilesToText/issues) · [View source](https://github.com/dareon664-wq/MergeFilesToText)

</div>
