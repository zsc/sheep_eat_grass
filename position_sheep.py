import random
import math

def calculate_perspective_sheep(num_sheep=6):
    """
    Calculate sheep positions with proper perspective.
    Sheep further back (higher Y) should be smaller and positioned correctly on ground.
    """
    
    # Ground starts at y=400
    ground_y = 400
    
    # Horizon line (vanishing point) roughly at y=250
    horizon_y = 250
    
    # Main sheep for reference (already in the SVG)
    main_sheep = {
        'x': 300,
        'y': 350,  # Position on ground
        'scale': 1.0,
        'base_height': 150  # Base sheep body height
    }
    
    sheep_list = []
    
    # Generate random sheep positions
    for i in range(num_sheep):
        # Random x position across the field
        x = random.randint(50, 750)
        
        # Random depth - further back means closer to horizon
        # Y ranges from 280 (far) to 380 (close)
        y = random.randint(280, 380)
        
        # Calculate scale based on perspective
        # Linear perspective: objects appear smaller as they approach horizon
        distance_ratio = (y - horizon_y) / (main_sheep['y'] - horizon_y)
        scale = distance_ratio * 0.8  # 0.8 factor to make distant sheep smaller
        
        # Ensure minimum scale
        scale = max(scale, 0.3)
        scale = min(scale, 0.9)  # Don't make any sheep larger than 90% of main
        
        # Calculate actual sheep height with scale
        sheep_height = main_sheep['base_height'] * scale
        
        # Adjust y position so sheep's feet touch the ground
        # The sheep body starts at y=0 in its local coordinates
        # We need to position it so bottom of legs touch the calculated ground position
        leg_height = 45 * scale  # Leg height scales with sheep
        body_and_leg_height = sheep_height + leg_height * 0.95  # 0.95 because legs start at y=95
        
        # Ground position for this depth
        ground_at_depth = ground_y + (y - 280) * 0.5  # Ground slopes up slightly with distance
        
        # Final Y position (top of sheep group)
        final_y = ground_at_depth - body_and_leg_height
        
        # Random rotation for variety
        rotation = random.uniform(-20, 20)
        
        # Horizontal flip for some sheep
        flip = random.choice([False, True])
        
        sheep_list.append({
            'x': x,
            'y': final_y,
            'scale': scale,
            'rotation': rotation,
            'flip': flip,
            'depth': y  # Store depth for sorting
        })
    
    # Sort by depth (further back first, so they render behind closer sheep)
    sheep_list.sort(key=lambda s: s['depth'])
    
    return sheep_list

def generate_sheep_svg(sheep_list):
    """Generate SVG code for sheep"""
    svg_parts = []
    
    for i, sheep in enumerate(sheep_list):
        flip_transform = f"scale(-1, 1) translate(-200, 0)" if sheep['flip'] else ""
        
        svg_parts.append(f'''    <!-- Distant sheep {i+1} - perspective positioned -->
    <g transform="translate({sheep['x']:.0f}, {sheep['y']:.0f}) scale({sheep['scale']:.3f}) rotate({sheep['rotation']:.1f} 100 75)">
        <g transform="{flip_transform}">
            <!-- Import sheep body -->
            <image x="0" y="0" width="200" height="150" xlink:href="components/sheep-body.svg"/>
            
            <!-- Import sheep head (various positions) -->
            <image x="{-30 if i % 3 == 0 else -20}" y="{40 if i % 2 == 0 else 30}" width="80" height="80" xlink:href="components/sheep-head.svg"/>
            
            <!-- Import sheep legs -->
            <image x="20" y="95" width="25" height="45" xlink:href="components/sheep-leg-front-left.svg"/>
            <image x="50" y="97" width="25" height="45" xlink:href="components/sheep-leg-front-right.svg"/>
            <image x="125" y="95" width="25" height="45" xlink:href="components/sheep-leg-back-left.svg"/>
            <image x="155" y="96" width="25" height="45" xlink:href="components/sheep-leg-back-right.svg"/>
        </g>
    </g>''')
    
    return '\n\n'.join(svg_parts)

# Generate sheep positions
sheep_positions = calculate_perspective_sheep(5)  # 5 additional sheep

# Print debug info
for i, sheep in enumerate(sheep_positions):
    print(f"Sheep {i+1}: x={sheep['x']:.0f}, y={sheep['y']:.0f}, scale={sheep['scale']:.3f}, depth={sheep['depth']}")

# Generate SVG
sheep_svg = generate_sheep_svg(sheep_positions)

# Read current SVG
with open('main.svg', 'r') as f:
    svg_content = f.read()

# Remove old distant sheep
import re
pattern = r'    <!-- Distant sheep.*?</g>\n(?=\s*(?:</svg>|<!-- Sheep eating grass position -->))'
svg_content = re.sub(pattern, '', svg_content, flags=re.DOTALL)

# Find insertion point (after main sheep, before closing svg tag)
closing_tag = '</svg>'
insertion_point = svg_content.rfind(closing_tag)

# Insert new sheep (background sheep first, then main sheep stays on top)
main_sheep_pattern = r'(    <!-- Sheep eating grass position -->.*?</g>)'
main_sheep_match = re.search(main_sheep_pattern, svg_content, re.DOTALL)

if main_sheep_match:
    main_sheep_content = main_sheep_match.group(1)
    # Remove main sheep temporarily
    svg_content = svg_content.replace(main_sheep_content, '<!-- MAIN_SHEEP_PLACEHOLDER -->')
    
    # Add background sheep
    svg_content = svg_content.replace('<!-- MAIN_SHEEP_PLACEHOLDER -->', 
                                     sheep_svg + '\n\n' + main_sheep_content)

# Write updated SVG
with open('main.svg', 'w') as f:
    f.write(svg_content)

print(f"\nGenerated {len(sheep_positions)} sheep with proper perspective positioning")
