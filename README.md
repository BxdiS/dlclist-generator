# DLC List Generator

Generate a ready-to-use list of your GTA V DLC mods in `<Item>dlcpacks:/DLC_NAME/</Item>` format

---

## Features

* Generate `<Item>` lines
* Unique output file names
* Folder selection dialog
* No external dependencies

---

## Requirements

* Python 3.x (with `tkinter` included)

---

## Usage

Run the script:

```bash
python main.py
```

Steps:

1. Select the folder containing your DLCs when prompted.
2. The script scans all subfolders.
3. A text file is generated in the same folder as the script with a unique timestamped name.
4. Open the text file and copy all lines into your `dlclist.xml`:

```
<Path To GTA V>...\mods\update\update.rpf\common\data\dlclist.xml
```

---

## Notes

* Keeps your DLC folder names as-is — avoid special symbols for best results.
* Each run creates a new file; previous files are not overwritten.

---

## License

MIT License
