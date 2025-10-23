import os
import sys
import scipy.special
from cx_Freeze import setup, Executable

# Determine base type (None for console, 'Win32GUI' for GUI applications)
base = "Win32GUI"  # This ensures a GUI-based application without a console

# List of executables to be created, with an icon
executables = [Executable("invoicing.py", base=base, icon="paypal.ico")]

# List of packages your application depends on
packages = [
    "idna", "os", "shutil", "csv", "time", "numpy", "pandas", "requests",
    "matplotlib", "scipy", "openpyxl", "bs4", "sqlalchemy", "pytz",
    "defusedxml", "xlrd", "pyxlsb", "lxml", "pyarrow", "fsspec",
    "botocore", "socks", "cryptography", "chardet", "tkinter", "xml"
    # Add other packages as needed
]

# Exclude any unnecessary modules
excludes = []

# Include any additional files or folders
include_files = [
    "paypal.ico"  # Ensure the icon is in the same folder as this script
]

# Build options
options = {
    'build_exe': {
        'packages': packages,
        'excludes': excludes,
        'include_files': include_files,  # Include the icon
        'include_msvcr': True,  # Include Microsoft Visual C++ Redistributable
        'optimize': 2,  # Optimization level (0, 1, or 2)
    },
}

setup(
    name="PaypalInvoice",
    version="1.2.3",
    description="Generic Description",
    options=options,
    executables=executables
)
