from PIL import Image

img = Image.open("output.png")
pixels = img.load()

binary_data = ""

for y in range(img.height):
    for x in range(img.width):
        r, g, b = pixels[x, y]
        binary_data += str(r & 1)

decoded_text = ""
for i in range(0, len(binary_data), 8):
    byte = binary_data[i:i+8]
    if len(byte) < 8:
        break
    decoded_text += chr(int(byte, 2))

    if "###END###" in decoded_text:
        decoded_text = decoded_text.replace("###END###", "")
        break

print("Words:", decoded_text)