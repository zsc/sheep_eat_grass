import random

def generate_random_grass(num_grass=120, width=800, height=200, y_start=400):
    grass_elements = []
    
    for i in range(num_grass):
        # Random position
        x = random.randint(-50, width - 50)
        y = y_start + random.randint(10, height - 50)
        
        # Random size variation - make grass bigger and more varied
        scale = random.uniform(0.9, 1.5)
        w = int(100 * scale)
        h = int(90 * scale)
        
        # Random rotation
        rotation = random.uniform(-15, 15)
        
        # Random skew for more natural look
        skew_x = random.uniform(-5, 5)
        
        # Build transform string
        transforms = []
        if rotation != 0 or skew_x != 0:
            center_x = x + w/2
            center_y = y + h/2
            transforms.append(f"rotate({rotation:.1f} {center_x:.1f} {center_y:.1f})")
            if skew_x != 0:
                transforms.append(f"skewX({skew_x:.1f})")
        
        transform_str = f' transform="{" ".join(transforms)}"' if transforms else ''
        
        grass_elements.append(
            f'    <image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="components/grass.svg"{transform_str}/>'
        )
    
    return '\n'.join(grass_elements)

# Generate the grass elements - more grass for lush meadow
grass_html = generate_random_grass(num_grass=120)

# Read the current SVG
with open('main.svg', 'r') as f:
    svg_content = f.read()

# Find where to insert the grass (after ground, before sheep)
import re

# Remove old grass patterns
pattern = r'    <!-- Import grass patches.*?(?=    <!-- Sheep eating grass position -->)'
svg_content = re.sub(pattern, '', svg_content, flags=re.DOTALL)

# Also remove the single grass being eaten line
svg_content = re.sub(r'    <!-- Grass being eaten -->\n    <image.*?grass\.svg"/>\n', '', svg_content)

# Insert new grass
insertion_point = svg_content.find('    <!-- Sheep eating grass position -->')
new_grass_section = f'''    <!-- Randomly generated grass patches -->
{grass_html}
    
'''

svg_content = svg_content[:insertion_point] + new_grass_section + svg_content[insertion_point:]

# Write the updated SVG
with open('main.svg', 'w') as f:
    f.write(svg_content)

print(f"Generated {120} random grass patches with variations in position, size, rotation, and skew")
