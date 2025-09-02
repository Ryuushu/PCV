from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.widgets import RectangleSelector

# Buka gambar
img = Image.open("11.png").convert("L")

# Variabel global untuk simpan koordinat crop
coords = []

def line_select_callback(eclick, erelease):
    """Callback saat kotak seleksi selesai dibuat"""
    global coords
    x1, y1 = int(eclick.xdata), int(eclick.ydata)
    x2, y2 = int(erelease.xdata), int(erelease.ydata)
    coords = [x1, y1, x2, y2]
    print(f"Koordinat crop: {coords}")

def toggle_selector(event):
    """Exit dengan tombol 'q'"""
    if event.key in ['Q', 'q']:
        plt.close()

fig, ax = plt.subplots(1, figsize=(8,6))
ax.imshow(img, cmap="gray")
ax.set_title("Drag mouse untuk pilih area cropping (tekan Q untuk selesai)")

# Buat RectangleSelector (versi baru)
rs = RectangleSelector(
    ax, line_select_callback,
    useblit=True,
    button=[1],       # hanya mouse kiri
    minspanx=5, minspany=5,
    spancoords='pixels',
    interactive=True
)

plt.connect('key_press_event', toggle_selector)
plt.show()

# Setelah user pilih kotak, lakukan cropping
if coords:
    x1, y1, x2, y2 = coords
    crop_img = img.crop((x1, y1, x2, y2))
    crop_img.save("hasil_cropping_ui.jpg")
    crop_img.show()
