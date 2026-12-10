"""Asset Audit v0.1: count files and check their storage size."""

from pathlib import Path


def audit_folder(folder):
    if not folder.is_dir():
        print("Folder not found:", folder)
        return

    model_types = [".blend", ".obj", ".fbx", ".glb", ".gltf", ".stl"]
    texture_types = [".png", ".jpg", ".jpeg", ".tga", ".exr", ".hdr"]

    total_files = 0
    models = 0
    textures = 0
    other_files = 0
    total_size = 0
    largest_file = "None"
    largest_size = 0

    for file in sorted(folder.iterdir()):
        if file.name.startswith(".") or file.is_symlink() or not file.is_file():
            continue

        size = file.stat().st_size
        extension = file.suffix.lower()

        total_files += 1
        total_size += size

        if extension in model_types:
            models += 1
        elif extension in texture_types:
            textures += 1
        else:
            other_files += 1

        if size >= largest_size:
            largest_file = file.name
            largest_size = size

    print("ASSET AUDIT v0.1")
    print("Folder:", folder.name)
    print("Files:", total_files)
    print("Models:", models)
    print("Textures:", textures)
    print("Other files:", other_files)
    print("Total size:", total_size, "bytes")
    print("Largest file:", largest_file)
    print("Largest file size:", largest_size, "bytes")


if __name__ == "__main__":
    folder = Path(__file__).parent / "sample_assets"
    audit_folder(folder)
