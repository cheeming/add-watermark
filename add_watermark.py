from PIL import Image, ImageDraw, ImageFont, ExifTags

import sys

def get_effective_image_dimensions(img):
    width, height = img.size
    exif_data = img._getexif()

    orientation = None
    if exif_data:
        for tag_id, value in exif_data.items():
            tag_name = ExifTags.TAGS.get(tag_id, tag_id)
            if tag_name == 'Orientation':
                orientation = value
                # Orientation values 5, 6, 7, 8 indicate a 90 or 270 degree rotation
                # which swaps width and height relative to the raw pixel data.
                if value in (5, 6, 7, 8):
                    return height, width, value  # Swap width and height
                break # Found orientation, no need to continue loop

    return width, height, orientation # No orientation tag or standard orientation

# 1. Load the image
image = Image.open(sys.argv[1])

width, height, orientation = get_effective_image_dimensions(image)

# 1.a rotate the image before drawing
if orientation == 6:
    image = image.rotate(-90, expand=True)

# 2. Create a drawing context
draw = ImageDraw.Draw(image)

# 3. Define text properties
text = "#cheeming"
font = ImageFont.truetype("NotoSansCJK-Black.ttc", 130)  # Use a valid font file
text_color = (255, 255, 255)  # Red color (RGB)

# 4. Position the text (top-left corner)
x = 140
y = height - 100 - 200

# 5. Draw the text
draw.text((x, y), text, font=font, fill=text_color)

# 6. Save the modified image
output_file = sys.argv[1].split('/')[-1]
image.save("out/" + output_file)
