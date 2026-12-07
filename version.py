"""Single source of truth for the application version (MAJOR.MINOR.PATCH).

Each release is tagged in Git as v<__version__>. Read by the About dialog
and by the PyInstaller .spec files (embedded as Windows file metadata).
"""

__version__ = "1.0.0"
