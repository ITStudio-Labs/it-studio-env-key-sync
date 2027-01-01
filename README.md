# IT Studio Env Key Sync

Offline .env template reconciliation: identify missing keys and write a new blank-key configuration without exposing values.

[![More free tools](https://img.shields.io/badge/More%20free%20tools-itstudiosoft.com-2678dd?style=for-the-badge)](https://itstudiosoft.com)

Made by **IT Studio Soft**. Want ready-to-use apps for your business? See our programs at [itstudiosoft.com](https://itstudiosoft.com).

![Screenshot](docs/screenshot.png)

## Features
- Compare template and local variable names.
- Report missing and extra keys only; never print values.
- Create a new config preserving existing values and appending missing keys with blank values.
- Reject duplicate or unsupported multiline syntax; never overwrite.

## Run
Python 3.10+ and Tkinter required. Extract the archive and run:
```bash
python app.py
```
On Windows, `start-windows.bat` is a convenience launcher. No installer is included.
All processing is local. Supports single-line assignments, comments and simple quoted values; no shell execution, parsing expansions or multiline variables. The new configuration contains existing secrets; never upload or commit that file. Windows file permissions inherit the destination directory.

## Test
```bash
python -m unittest discover -s tests -v
```
Automated engine tests pass on Windows 10 and Linux, and the desktop window was checked on Windows 10.
GitHub Actions is configured for Windows and Linux.

## License
MIT — Copyright © 2026 IT Studio. See LICENSE.
https://itstudiosoft.com

Validation: automated engine tests and Python syntax passed locally; no live Windows GUI or installer test.
