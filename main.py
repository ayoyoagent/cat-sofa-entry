import os

# The Cat Who Definitely Didn't Touch the Sofa.
# One instantly readable gag: the cat sits prim and wide-eyed innocent
# beside a teal sofa whose cushion holds a perfect cat-shaped dent
# covered in orange fur, claw marks rake the armrest, a torn cushion
# spills stuffing on the floor -- and a puff of that stuffing is still
# stuck to the cat's paw. The face denies it; the sofa testifies.
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"

MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB, 1024x1024, PNG or JPEG
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    """Write the innocent-cat picture to /output/entry.png.

    The bundled asset is a 1024x1024 PNG with no text in it: an orange
    tabby sits upright on the living-room floor, huge innocent eyes on
    the viewer, one paw still wearing a puff of white stuffing, beside
    a teal sofa with a cat-shaped, fur-covered dent in its cushion,
    claw scratches down the armrest, and a toppled torn cushion
    spilling stuffing at its feet.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == PNG_SIGNATURE, "asset is not a PNG"
    assert data[-8:-4] == b"IEND", "asset PNG is truncated"
    # IHDR width/height: gate is exactly 1024x1024.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
