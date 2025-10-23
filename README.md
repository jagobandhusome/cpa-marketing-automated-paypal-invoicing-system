# cpa-marketing-automated-paypal-invoicing-system
This is a Python build configuration file using cx_Freeze to create a standalone executable from a Python script. It packages the invoicing.py application with all its dependencies into a Windows executable with a GUI interface and custom PayPal icon.
# PayPal Invoice Application

A standalone desktop application for PayPal invoice management built with Python and packaged as a Windows executable.

## 🚀 Features

- GUI-based invoice management (no command line required)
- PayPal integration capabilities
- Data processing with pandas and numpy
- Excel file support (xlsx, xlsb formats)
- Data visualization with matplotlib
- Secure XML processing
- Database connectivity with SQLAlchemy

## 📦 Dependencies

The application uses the following Python packages:

### Core Data Processing
- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing
- `openpyxl` - Excel file handling
- `xlrd` - Legacy Excel file support
- `pyxlsb` - Excel Binary file support

### GUI & System
- `tkinter` - Graphical user interface
- `os`, `shutil` - File system operations

### Web & Security
- `requests` - HTTP requests
- `bs4` (BeautifulSoup) - Web scraping
- `defusedxml` - Secure XML processing
- `cryptography` - Encryption capabilities
- `socks` - Proxy support

### Data Visualization & Analysis
- `matplotlib` - Charting and plotting
- `scipy` - Scientific computing

### Database & Storage
- `sqlalchemy` - Database ORM
- `pyarrow` - Apache Arrow support
- `fsspec` - File system specifications
- `botocore` - AWS SDK core

### Utilities
- `pytz` - Timezone support
- `chardet` - Character encoding detection
- `lxml` - XML and HTML processing

## 🛠️ Installation

### For End Users
Download the pre-built executable from the releases section.

### For Developers
1. Clone the repository:
   ```bash
   git clone [repository-url]
   cd [project-directory]
