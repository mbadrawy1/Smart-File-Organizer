# 📁 Smart File Organizer

A Python-based file organizer that automatically sorts files into categorized folders based on their file type. Keep your directories clean and organized with just one command.

## ✨ Features

- **Automatic File Classification** — Sorts files into categories like Images, Documents, Videos, Music, Archives, Code, and Executables.
- **Smart Extension Mapping** — Supports 50+ file extensions across 7 categories with an "Others" fallback.
- **Duplicate Protection** — Skips files that already exist in the destination to prevent accidental overwrites.
- **Organized Output** — Creates a clean `Organized Files/` directory with category subfolders.
- **Summary Report** — Displays a summary of organized, skipped, and total files after each run.

## 📂 Supported Categories

| Category      | Extensions                                                        |
| ------------- | ----------------------------------------------------------------- |
| 🖼️ Images     | jpg, jpeg, png, gif, bmp, svg, webp, tiff                        |
| 📄 Documents  | pdf, doc, docx, txt, rtf, md, xls, xlsx, ppt, pptx               |
| 🎬 Videos     | mp4, mkv, mov, avi, wmv, flv, webm                               |
| 🎵 Music      | mp3, wav, aac, flac, ogg, m4a                                    |
| 🗜️ Archives   | zip, rar, 7z, tar, gz, iso                                       |
| 💻 Code       | py, js, html, css, java, cpp, c, php, rb, json, xml              |
| ⚙️ Executables | exe, dmg, app, deb, rpm                                          |
| 📦 Others     | Any file type not listed above                                   |

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/mbadrawy1/Smart-File-Organizer.git
   cd Smart-File-Organizer
   ```

2. No additional dependencies required — uses only Python standard library modules (`os`, `shutil`, `pathlib`).

### Usage

1. Place the files you want to organize inside the `test_folders` directory (or update the target path in `main.py`).

2. Run the organizer:
   ```bash
   python main.py
   ```

3. Check the output — your files will be moved into `test_folders/Organized Files/` with category subfolders:
   ```
   test_folders/
   └── Organized Files/
       ├── Images/
       ├── Documents/
       ├── Videos/
       ├── Music/
       ├── Archives/
       ├── Code/
       ├── Executables/
       └── Others/
   ```

### Example Output

```
Moved photo.jpg -> Images/
Moved report.pdf -> Documents/
Moved song.mp3 -> Music/
Skipping notes.txt: Already exists in destination.

--- Summary ---
Files organized: 3
Files skipped (duplicates/errors): 1
Total files processed: 4
```

## 🏗️ Project Structure

```
Smart-File-Organizer/
├── main.py          # Entry point — configure target folder and run
├── organizer.py     # FileOrganizer class with all sorting logic
├── test_folders/    # Default target directory for organizing
└── README.md
```

## 🔧 Customization

You can easily customize the organizer by editing `organizer.py`:

- **Add new categories** — Add a new key-value pair to the `self.structure` dictionary.
- **Add new extensions** — Append extensions to an existing category's list.
- **Change target folder** — Update the `target_folder` variable in `main.py`.

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request.

---

Made with ❤️ by [mbadrawy1](https://github.com/mbadrawy1)
