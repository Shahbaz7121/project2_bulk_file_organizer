# Bulk File Organizer & Renamer

A Python CLI tool that automatically sorts messy files into organized subfolders by type and renames them with clean, sequential names.

## Features

- Sorts files into folders by extension (Images, PDFs, Documents, etc.)
- Renames files with clean sequential numbering (images_001.jpg, images_002.png)
- Custom prefix support for client-specific naming
- Handles unknown file types gracefully
- Summary report after organizing

## Usage

Basic usage:

    python organizer.py --source "path/to/messy/folder"

With custom prefix:

    python organizer.py --source "path/to/messy/folder" --prefix client_project

Show help:

    python organizer.py --help
    
## Supported File Types

| Extension | Folder |
|-----------|--------|
| .jpg .png | Images |
| .pdf | PDFs |
| .txt | TextFiles |
| .docx .pptx .xlsx | Documents |
| .csv | Data |
| .py | Code |
| .mp3 | Audio |
| .mp4 | Video |
| Others | Other |

## Built With

- Python 3
- os, shutil, argparse (standard library only — no dependencies!)

## Author

Shahbaz Ghalib — BS Mechatronics Engineering, NUST CEME
- GitHub: https://github.com/Shahbaz7121
- LinkedIn: https://www.linkedin.com/in/shahbaz-ghalib/