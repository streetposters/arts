from PIL import Image

Image.MAX_IMAGE_PIXELS = None

img = Image.open("streetposter.logo.png")
print("before:", img.size)
img.thumbnail((600, 300), reducing_gap=2.0)
img = img.convert("RGBA").quantize(colors=128, method=Image.Quantize.FASTOCTREE)
img.save("logo_small.png", optimize=True)
print("after:", img.size)