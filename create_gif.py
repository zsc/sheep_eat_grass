from PIL import Image, ImageDraw, ImageFont
import glob
import os

# Read English captions from file
captions_file = 'sheep_pngs/captions_english.txt'
with open(captions_file, 'r', encoding='utf-8') as f:
    captions = [line.strip() for line in f.readlines() if line.strip()]

print(f"Found {len(captions)} captions")

# Get all PNG files in order
png_files = sorted(glob.glob('sheep_pngs/截屏*.png'))
print(f"Found {len(png_files)} PNG files")

# Load images
images = []
for i, png_file in enumerate(png_files):
    img = Image.open(png_file)
    
    # Add caption to image
    if i < len(captions):
        # Create a new image with space for caption
        new_height = img.height + 150
        new_img = Image.new('RGB', (img.width, new_height), 'white')
        new_img.paste(img, (0, 0))
        
        # Draw caption
        draw = ImageDraw.Draw(new_img)
        caption_text = captions[i]
        
        # Try to use a system font, fallback to default if not available
        try:
            font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 40)
        except:
            try:
                font = ImageFont.truetype('/System/Library/Fonts/Arial.ttf', 40)
            except:
                font = ImageFont.load_default()
        
        # Wrap text if too long
        max_width = img.width - 40
        words = caption_text.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            if bbox[2] - bbox[0] <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    lines.append(word)
                    current_line = []
        if current_line:
            lines.append(' '.join(current_line))
        
        # Draw wrapped text
        y_offset = img.height + 10
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            text_width = bbox[2] - bbox[0]
            x = (img.width - text_width) // 2
            draw.text((x, y_offset), line, fill='black', font=font)
            y_offset += 50
        
        images.append(new_img)
    else:
        images.append(img)

# Save as GIF
if images:
    images[0].save('sheep_evolution.gif',
                   save_all=True,
                   append_images=images[1:],
                   duration=4000,  # 2 seconds per frame
                   loop=0)  # Infinite loop
    print(f"Created sheep_evolution.gif with {len(images)} frames")
else:
    print("No images found to create GIF")
