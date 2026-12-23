"""ShibaBaristaLatteArt - one focused Shiba barista, one perfect pour.
Copies the shipped entry.png to the output directory after verifying its
PNG signature, dimensions, and size. Standard library only."""
import os, shutil, struct
def verify(path):
    size = os.path.getsize(path)
    if size == 0 or size > 1_048_576: raise ValueError(f"entry image is {size} bytes, outside the gate")
    with open(path, "rb") as handle: header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n": raise ValueError("entry image is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if width > 1024 or height > 1024: raise ValueError(f"entry image is {width}x{height}, over the gate")
    return width, height, size
def main():
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    width, height, size = verify(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):  # Clear contents only; the directory may be a mount point.
        child = os.path.join(out_dir, name)
        shutil.rmtree(child) if os.path.isdir(child) and not os.path.islink(child) else os.remove(child)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination); verify(destination)
    print(f"Wrote {destination}: {width}x{height} PNG, {size} bytes.")
    print("The Shiba has nailed the pour. Again.")
    return 0
if __name__ == "__main__": raise SystemExit(main())
