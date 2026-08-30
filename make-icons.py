from PIL import Image, ImageEnhance

source = r"C:\Users\Brozerker\Downloads\03dcbfe0-121f-4f1e-bc01-79bd67cb5960.png"
output = r"C:\clean-exit\public\icons"

img = Image.open(source).convert("RGBA")

# Crop some outer space so the actual symbol fills Brave's icon slot.
w, h = img.size
crop = img

# Make square without stretching.
size = max(crop.size)

canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))

x = (size - crop.width) // 2
y = (size - crop.height) // 2

canvas.paste(crop, (x, y), crop)

# Slight contrast boost helps the tiny toolbar icon.
canvas = ImageEnhance.Contrast(canvas).enhance(1.1)

for px in [16, 32, 48, 128]:
    resized = canvas.resize((px, px), Image.Resampling.LANCZOS)
    resized.save(fr"{output}\icon{px}.png")

print("Clean Exit icons created!")