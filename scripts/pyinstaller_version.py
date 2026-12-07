"""Builds the Windows version resource embedded in the PyInstaller executable.

Shared by CircuitEditor.spec and CircuitEditor-onefile.spec so both read the
version from version.py. Build-time only; not imported by the app.
"""

from PyInstaller.utils.win32.versioninfo import (
    FixedFileInfo,
    StringFileInfo,
    StringStruct,
    StringTable,
    VarFileInfo,
    VarStruct,
    VSVersionInfo,
)

from version import __version__


def make_version_info() -> VSVersionInfo:
    numbers = tuple(int(part) for part in __version__.split(".")) + (0,)
    return VSVersionInfo(
        ffi=FixedFileInfo(filevers=numbers, prodvers=numbers),
        kids=[
            StringFileInfo([
                # 0409 = US English, 04B0 = Unicode code page.
                StringTable("040904B0", [
                    StringStruct("CompanyName", "Felipe Prandini de Mattos Feijó"),
                    StringStruct("FileDescription", "Simulador Didático de Sistemas Fluidomecânicos"),
                    StringStruct("FileVersion", __version__),
                    StringStruct("InternalName", "CircuitEditor"),
                    StringStruct("LegalCopyright", "Copyright (C) 2026 Felipe Prandini de Mattos Feijó. GPL-3.0-or-later."),
                    StringStruct("OriginalFilename", "CircuitEditor.exe"),
                    StringStruct("ProductName", "CircuitEditor"),
                    StringStruct("ProductVersion", __version__),
                ]),
            ]),
            VarFileInfo([VarStruct("Translation", [0x0409, 0x04B0])]),
        ],
    )
