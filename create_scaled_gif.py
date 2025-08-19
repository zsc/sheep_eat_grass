from PIL import Image

# Open the original GIF
original_gif = Image.open('sheep_evolution.gif')

# Get all frames
frames = []
durations = []
try:
    while True:
        # Convert to RGBA to handle any transparency
        frame = original_gif.copy()
        if frame.mode != 'RGBA':
            frame = frame.convert('RGBA')
        
        # Resize each frame to half size
        width, height = frame.size
        new_size = (width // 2, height // 2)
        resized_frame = frame.resize(new_size, Image.Resampling.LANCZOS)
        
        # Convert back to RGB for GIF
        if resized_frame.mode == 'RGBA':
            rgb_frame = Image.new('RGB', resized_frame.size, (255, 255, 255))
            rgb_frame.paste(resized_frame, mask=resized_frame.split()[3] if len(resized_frame.split()) == 4 else None)
            resized_frame = rgb_frame
        
        frames.append(resized_frame)
        
        # Try to get duration
        try:
            durations.append(original_gif.info.get('duration', 2000))
        except:
            durations.append(2000)
        
        original_gif.seek(original_gif.tell() + 1)
except EOFError:
    pass

# Save the scaled GIF
if frames:
    frames[0].save('sheep_evolution_half.gif',
                   save_all=True,
                   append_images=frames[1:],
                   duration=2000,  # Keep same duration
                   loop=0)
    print(f"Created sheep_evolution_half.gif with {len(frames)} frames at 50% scale")
    print(f"Original size: {width * 2} x {height * 2}")
    print(f"New size: {frames[0].size}")
else:
    print("No frames found in the GIF")