# Asset Audit — first version

A small Python project for inspecting the files in a 3D asset folder.

## Features

- Count model files, texture images, and other files.
- Add up the size of all scanned files.
- Show the largest file and its size.

Version 0.1 scans the files directly inside one folder. It skips subfolders, hidden files, and symbolic links. File types are identified by extension; it does not open or validate a 3D model's contents. The summary is printed in the terminal.

## Run it

Open this folder in VS Code. Choose **Terminal > New Terminal** and run:

```sh
python3 asset_audit.py
```

You can also use the **Run Python File** button in VS Code, or press **Command + Shift + B** to run the configured sample task.

Python is already installed on this Mac. No extra packages are required.

## Sample folder

The `sample_assets` folder contains five small files: two OBJ model files, two PNG texture images, and one text file. They sit directly inside the folder so this first version can count them.

Expected counts:

```text
Files: 5
Models: 2
Textures: 2
Other files: 1
```

See [sample_output.txt](sample_output.txt) for the full result.

## Try another folder

Near the bottom of `asset_audit.py`, replace this line:

```python
folder = Path(__file__).parent / "sample_assets"
```

with a path to a folder you choose:

```python
folder = Path("/absolute/path/to/your/asset-folder")
```

## Read the code in this order

1. **Counters:** variables such as `models` and `total_size` start at zero.
2. **Loop:** `folder.iterdir()` gives us each item in the folder.
3. **Conditions:** `if`, `elif`, and `else` decide which counter to increase.
4. **Largest file:** compare each size with the largest size seen so far.
5. **Output:** `print()` displays the final summary.

A few useful `Path` methods:

| Code | Meaning |
| --- | --- |
| `folder.is_dir()` | Check that the folder exists |
| `folder.iterdir()` | List its immediate contents |
| `file.is_file()` | Check whether an item is a file |
| `file.suffix.lower()` | Get its extension in lowercase |
| `file.stat().st_size` | Get its size in bytes |

The last two lines choose the sample folder next to this script and pass it to `audit_folder()`. The `if __name__ == "__main__":` line makes that happen when you run the file, while allowing the tests to import the function without automatically running the demo.

## Check it

```sh
python3 -m unittest discover -s tests -v
```

The five tests check counts and sizes, an empty folder, a zero-byte file, skipped entries, and a missing folder. You can also choose **Terminal > Run Task > Asset Audit: run tests**.

For a small manual experiment, copy `cube.obj` within `sample_assets`, run the program, and check that the file and model counts each increase by one.

## Planned upgrades

- Scan folders inside the selected folder.
- Detect duplicate file contents.
- Save a Markdown report.

These are future steps; version 0.1 focuses on a small program whose logic is easy to follow.
