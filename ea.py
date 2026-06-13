import skia
import emoji
import zipfile
import multiprocessing
import os
from concurrent.futures import ProcessPoolExecutor

# 1. Setup metadata: Using Unicode codepoints as class IDs
EMOJI_LIST = list(emoji.EMOJI_DATA.keys())
# Convert emoji to Unicode codepoint string (e.g., U+1F600)
def get_unicode_id(e):
    return "U+" + "-".join([f"{ord(c):04X}" for c in e])

# Total per class: 100 (Train) + 15 (Test) = 115
TASKS = []
for e in EMOJI_LIST:
    u_id = get_unicode_id(e)
    for i in range(115):
        TASKS.append((e, u_id, i))

def init_worker():
    global FONT
    # Ensure Noto Color Emoji is installed in your system/Colab environment
    FONT = skia.Font(skia.Typeface.MakeFromName("Noto Color Emoji", skia.FontStyle.Normal()), 48)

def render_worker(task):
    e, u_id, i = task
    # Setup surface
    surface = skia.Surface(64, 64)
    canvas = surface.getCanvas()
    canvas.clear(skia.ColorTRANSPARENT)

    # Draw emoji
    blob = skia.TextBlob.MakeFromString(e, FONT)
    canvas.drawTextBlob(blob, 0, 48, skia.Paint(AntiAlias=True))

    # Snapshot to PNG
    image = surface.makeImageSnapshot()
    data = image.encodeToData(skia.EncodedImageFormat.kPNG, 100)

    # Path logic: train (0-99), test (100-114)
    split = "train" if i < 100 else "test"
    path = f"{split}/{u_id}/{u_id}_{i}.png"
    return path, data.bytes()

def run_extreme_pipeline():
    print(f"Starting pipeline on {multiprocessing.cpu_count()} cores...")

    with zipfile.ZipFile("emojillover.zip", 'w', compression=zipfile.ZIP_STORED) as zf:
        with ProcessPoolExecutor(max_workers=multiprocessing.cpu_count(), initializer=init_worker) as executor:
            for count, (path, data) in enumerate(executor.map(render_worker, TASKS, chunksize=1000), 1):
                zf.writestr(path, data)
                if count % 10000 == 0:
                    print(f"Progress: {count}/{len(TASKS)} rendered...")

    print("Success: emojillover.zip created with train/test splits.")

if __name__ == "__main__":
    # Required for Colab/Linux environments
    os.system("apt-get install -y fonts-noto-color-emoji")
    run_extreme_pipeline()
