import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path
import math
import random

# Set a consistent style for all kolams
plt.style.use('default')

class KolamType:
    TAMIL_NADU = 1
    KERALA = 2
    ANDHRA_PRADESH = 3
    KARNATAKA = 4
    MAHARASHTRA = 5
    TELANGANA = 6
    GOA = 7
    GUJARAT = 8
    RAJASTHAN = 9
    UNKNOWN = 10

def generate_all_kolams():
    """Generate sample kolam images for all regional styles"""
    kolam_types = {
        KolamType.TAMIL_NADU: "Tamil Nadu",
        KolamType.KERALA: "Kerala",
        KolamType.ANDHRA_PRADESH: "Andhra Pradesh",
        KolamType.KARNATAKA: "Karnataka",
        KolamType.MAHARASHTRA: "Maharashtra",
        KolamType.TELANGANA: "Telangana",
        KolamType.GOA: "Goa",
        KolamType.GUJARAT: "Gujarat",
        KolamType.RAJASTHAN: "Rajasthan",
        KolamType.UNKNOWN: "Generic"
    }
    
    # Create a figure with subplots for each kolam type (4x3 grid for 10 kolams)
    fig, axes = plt.subplots(4, 3, figsize=(15, 18))
    axes = axes.flatten()
    
    for i, (kolam_type, name) in enumerate(kolam_types.items()):
        if i < len(axes):  # Make sure we don't exceed the number of axes
            ax = axes[i]
            generate_kolam(ax, kolam_type)
            ax.set_title(f"{name} Kolam", fontsize=14, fontweight='bold')
            ax.set_aspect('equal')
            ax.axis('off')
    
    # Hide any unused axes
    for i in range(len(kolam_types), len(axes)):
        axes[i].set_visible(False)
    
    plt.tight_layout()
    plt.savefig('all_kolam_types.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Also generate individual images
    for kolam_type, name in kolam_types.items():
        fig, ax = plt.subplots(figsize=(8, 8))
        generate_kolam(ax, kolam_type)
        ax.set_title(f"{name} Kolam", fontsize=16, fontweight='bold')
        ax.set_aspect('equal')
        ax.axis('off')
        plt.savefig(f'{name.lower().replace(" ", "_")}_kolam.png', dpi=300, bbox_inches='tight')
        plt.close()

def generate_kolam(ax, kolam_type, size=400):
    """Generate a specific type of kolam"""
    # Set background color
    ax.set_facecolor('#fff9e6')  # Traditional light yellow background
    
    if kolam_type == KolamType.TAMIL_NADU:
        draw_tamil_nadu_kolam(ax, size)
    elif kolam_type == KolamType.KERALA:
        draw_kerala_kolam(ax, size)
    elif kolam_type == KolamType.ANDHRA_PRADESH:
        draw_andhra_kolam(ax, size)
    elif kolam_type == KolamType.KARNATAKA:
        draw_karnataka_kolam(ax, size)
    elif kolam_type == KolamType.MAHARASHTRA:
        draw_maharashtra_kolam(ax, size)
    elif kolam_type == KolamType.TELANGANA:
        draw_telangana_kolam(ax, size)
    elif kolam_type == KolamType.GOA:
        draw_goa_kolam(ax, size)
    elif kolam_type == KolamType.GUJARAT:
        draw_gujarat_kolam(ax, size)
    elif kolam_type == KolamType.RAJASTHAN:
        draw_rajasthan_kolam(ax, size)
    else:
        draw_generic_kolam(ax, size)

def draw_tamil_nadu_kolam(ax, size):
    """Draw a Tamil Nadu style kolam with pulli (dots) and sikku (curved) patterns"""
    center = size / 2
    grid_size = 5
    spacing = size / (grid_size + 1)
    
    # Draw dots in a grid pattern
    dots = []
    for i in range(1, grid_size + 1):
        for j in range(1, grid_size + 1):
            if (i + j) % 2 == 0:  # Create a checkerboard pattern
                dot = plt.Circle((j * spacing, i * spacing), spacing/15, 
                                color='black', fill=True, alpha=0.8)
                ax.add_patch(dot)
                dots.append((j * spacing, i * spacing))
    
    # Draw curved lines connecting dots
    for i in range(len(dots) - 1):
        for j in range(i + 1, len(dots)):
            x1, y1 = dots[i]
            x2, y2 = dots[j]
            dist = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            
            # Connect dots that are at specific distances
            if abs(dist - spacing * math.sqrt(2)) < 0.1 or abs(dist - spacing) < 0.1:
                # Draw curved lines instead of straight ones
                control_x = (x1 + x2) / 2 + (y2 - y1) / 4
                control_y = (y1 + y2) / 2 - (x2 - x1) / 4
                
                path = Path([(x1, y1), (control_x, control_y), (x2, y2)], 
                           [Path.MOVETO, Path.CURVE3, Path.CURVE3])
                patch = patches.PathPatch(path, facecolor='none', 
                                        edgecolor='red', linewidth=2, alpha=0.7)
                ax.add_patch(patch)

def draw_kerala_kolam(ax, size):
    """Draw a Kerala style kolam with floral patterns"""
    center = (size / 2, size / 2)
    max_radius = size / 3
    
    # Draw central flower
    draw_flower(ax, center, max_radius / 2, 8, 'orange')
    
    # Draw surrounding flowers
    for i in range(8):
        angle = i * math.pi / 4
        x = center[0] + max_radius * math.cos(angle)
        y = center[1] + max_radius * math.sin(angle)
        draw_flower(ax, (x, y), max_radius / 4, 6, 'green')
    
    # Draw connecting lines
    for i in range(8):
        angle = i * math.pi / 4
        x = center[0] + max_radius * 0.7 * math.cos(angle)
        y = center[1] + max_radius * 0.7 * math.sin(angle)
        
        # Draw decorative lines
        line = patches.Arc(center, max_radius * 1.4, max_radius * 1.4, 
                          theta1=angle*180/math.pi, theta2=(angle+0.5)*180/math.pi,
                          color='purple', linewidth=2)
        ax.add_patch(line)

def draw_andhra_kolam(ax, size):
    """Draw an Andhra Pradesh style muggu kolam with geometric patterns"""
    center = (size / 2, size / 2)
    
    # Draw concentric squares
    for i in range(1, 6):
        square_size = size * i / 6
        square = plt.Rectangle((center[0] - square_size/2, center[1] - square_size/2),
                             square_size, square_size, fill=False, 
                             color='blue', linewidth=2, alpha=0.8)
        ax.add_patch(square)
    
    # Draw diagonal lines
    for i in range(1, 6):
        offset = size * i / 12
        line1 = plt.Line2D([center[0] - offset, center[0] + offset],
                          [center[1] - offset, center[1] + offset],
                          color='red', linewidth=2)
        line2 = plt.Line2D([center[0] - offset, center[0] + offset],
                          [center[1] + offset, center[1] - offset],
                          color='red', linewidth=2)
        ax.add_line(line1)
        ax.add_line(line2)
    
    # Draw dots at intersections
    dot_radius = size / 40
    for i in range(-2, 3):
        for j in range(-2, 3):
            x = center[0] + i * size / 6
            y = center[1] + j * size / 6
            dot = plt.Circle((x, y), dot_radius, color='black', fill=True)
            ax.add_patch(dot)

def draw_karnataka_kolam(ax, size):
    """Draw a Karnataka style rangoli with star patterns"""
    center = (size / 2, size / 2)
    max_radius = size / 3
    
    # Draw central star
    draw_star(ax, center, max_radius / 2, 8, 'red')
    
    # Draw surrounding elements
    for i in range(8):
        angle = i * math.pi / 4
        radius = max_radius * 0.7
        
        # Draw lines from center
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        line = plt.Line2D([center[0], x], [center[1], y], 
                         color='green', linewidth=2)
        ax.add_line(line)
        
        # Draw small stars at endpoints
        draw_star(ax, (x, y), max_radius / 6, 5, 'blue')
    
    # Draw circular border
    circle = plt.Circle(center, max_radius, fill=False, 
                       color='orange', linewidth=3, linestyle='--')
    ax.add_patch(circle)

def draw_maharashtra_kolam(ax, size):
    """Draw a Maharashtra style rangoli with intricate patterns"""
    center = (size / 2, size / 2)
    
    # Draw multiple concentric circles with patterns
    for i, radius in enumerate(np.linspace(size/10, size/2, 8)):
        circle = plt.Circle(center, radius, fill=False, 
                           color=['red', 'blue', 'green', 'orange', 'purple', 'brown', 'pink', 'gray'][i],
                           linewidth=1.5, alpha=0.8)
        ax.add_patch(circle)
        
        # Draw patterns on circles
        for j in range(12):
            angle = j * math.pi / 6
            x = center[0] + radius * math.cos(angle)
            y = center[1] + radius * math.sin(angle)
            
            # Draw decorative elements
            if j % 2 == 0:
                decor = plt.Circle((x, y), radius/20, 
                                  color='red', fill=True, alpha=0.7)
            else:
                decor = plt.Rectangle((x - radius/40, y - radius/40), 
                                     radius/20, radius/20, 
                                     color='blue', fill=True, alpha=0.7)
            ax.add_patch(decor)
    
    # Draw central lotus pattern
    draw_flower(ax, center, size/10, 12, 'gold')

def draw_telangana_kolam(ax, size):
    """Draw a Telangana style muggu kolam"""
    center = (size / 2, size / 2)
    
    # Draw diamond grid
    for i in range(-3, 4):
        for j in range(-3, 4):
            if (i + j) % 2 == 0:
                x = center[0] + i * size / 8
                y = center[1] + j * size / 8
                
                # Draw small diamonds
                diamond = plt.Rectangle((x - size/40, y - size/40), 
                                       size/20, size/20, 
                                       angle=45, color='green', fill=True, alpha=0.7)
                ax.add_patch(diamond)
    
    # Draw connecting lines in a web pattern
    for i in range(8):
        angle = i * math.pi / 4
        x = center[0] + size/3 * math.cos(angle)
        y = center[1] + size/3 * math.sin(angle)
        
        # Draw curved connecting lines
        path = Path([center, (x, y)], 
                   [Path.MOVETO, Path.LINETO])
        patch = patches.PathPatch(path, facecolor='none', 
                                 edgecolor='red', linewidth=2, alpha=0.7)
        ax.add_patch(patch)

def draw_goa_kolam(ax, size):
    """Draw a Goa style kolam with Christian influences"""
    center = (size / 2, size / 2)
    
    # Draw cross in the center
    cross_size = size / 4
    vertical = plt.Rectangle((center[0] - cross_size/10, center[1] - cross_size/2),
                           cross_size/5, cross_size, color='blue', fill=True, alpha=0.8)
    horizontal = plt.Rectangle((center[0] - cross_size/2, center[1] - cross_size/10),
                             cross_size, cross_size/5, color='blue', fill=True, alpha=0.8)
    ax.add_patch(vertical)
    ax.add_patch(horizontal)
    
    # Draw floral patterns around the cross
    for i in range(8):
        angle = i * math.pi / 4
        radius = size / 3
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        draw_flower(ax, (x, y), size/12, 6, 'green')
    
    # Draw fish symbols (common in Christian kolams)
    for i in range(4):
        angle = i * math.pi / 2 + math.pi/4
        x = center[0] + size/5 * math.cos(angle)
        y = center[1] + size/5 * math.sin(angle)
        draw_fish(ax, (x, y), size/15)

def draw_gujarat_kolam(ax, size):
    """Draw a Gujarat style rangoli with symmetric patterns"""
    center = (size / 2, size / 2)
    
    # Draw symmetric swastika pattern
    swastika_size = size / 3
    for i in range(4):
        angle = i * math.pi / 2
        # Draw arms of swastika
        x1 = center[0] + swastika_size/3 * math.cos(angle)
        y1 = center[1] + swastika_size/3 * math.sin(angle)
        x2 = center[0] + swastika_size * math.cos(angle)
        y2 = center[1] + swastika_size * math.sin(angle)
        
        line = plt.Line2D([x1, x2], [y1, y2], color='red', linewidth=3)
        ax.add_line(line)
        
        # Draw perpendicular lines
        perp_angle = angle + math.pi/2
        x3 = x2 + swastika_size/3 * math.cos(perp_angle)
        y3 = y2 + swastika_size/3 * math.sin(perp_angle)
        
        line2 = plt.Line2D([x2, x3], [y2, y3], color='red', linewidth=3)
        ax.add_line(line2)
    
    # Draw decorative elements
    for i in range(8):
        angle = i * math.pi / 4
        radius = size / 4
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        
        # Draw small circles
        circle = plt.Circle((x, y), size/30, color='green', fill=True)
        ax.add_patch(circle)

def draw_rajasthan_kolam(ax, size):
    """Draw a Rajasthan style mandana with peacock motifs"""
    center = (size / 2, size / 2)
    
    # Draw peacock in the center
    draw_peacock(ax, center, size/4)
    
    # Draw decorative border patterns
    for i in range(16):
        angle = i * math.pi / 8
        radius = size / 2.5
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        
        # Draw traditional Rajasthani patterns
        if i % 2 == 0:
            draw_star(ax, (x, y), size/20, 5, 'red')
        else:
            draw_flower(ax, (x, y), size/25, 6, 'blue')
    
    # Draw concentric circles
    for i, radius in enumerate(np.linspace(size/5, size/2.2, 4)):
        circle = plt.Circle(center, radius, fill=False, 
                           color=['orange', 'green', 'purple', 'brown'][i],
                           linewidth=2, linestyle=':')
        ax.add_patch(circle)

def draw_generic_kolam(ax, size):
    """Draw a generic kolam with basic patterns"""
    center = (size / 2, size / 2)
    
    # Draw simple geometric pattern
    for i in range(1, 5):
        square_size = size * i / 5
        square = plt.Rectangle((center[0] - square_size/2, center[1] - square_size/2),
                             square_size, square_size, fill=False, 
                             color='black', linewidth=1.5, alpha=0.7)
        ax.add_patch(square)
    
    # Draw diagonal lines
    for i in range(1, 5):
        offset = size * i / 10
        line1 = plt.Line2D([center[0] - offset, center[0] + offset],
                          [center[1] - offset, center[1] + offset],
                          color='red', linewidth=2)
        line2 = plt.Line2D([center[0] - offset, center[0] + offset],
                          [center[1] + offset, center[1] - offset],
                          color='red', linewidth=2)
        ax.add_line(line1)
        ax.add_line(line2)
    
    # Draw central dot
    dot = plt.Circle(center, size/30, color='blue', fill=True)
    ax.add_patch(dot)

# Helper functions for drawing complex elements
def draw_flower(ax, center, radius, petals, color):
    """Draw a flower with specified number of petals"""
    for i in range(petals):
        angle = i * 2 * math.pi / petals
        x = center[0] + radius * math.cos(angle)
        y = center[1] + radius * math.sin(angle)
        
        # Draw petal as an ellipse
        ellipse = patches.Ellipse((x, y), radius, radius/2, 
                                angle=angle*180/math.pi, 
                                color=color, alpha=0.7)
        ax.add_patch(ellipse)
    
    # Draw center of flower
    center_circle = plt.Circle(center, radius/3, color='yellow', fill=True)
    ax.add_patch(center_circle)

def draw_star(ax, center, size, points, color):
    """Draw a star with specified number of points"""
    vertices = []
    for i in range(points * 2):
        angle = i * math.pi / points
        r = size if i % 2 == 0 else size / 2
        x = center[0] + r * math.cos(angle)
        y = center[1] + r * math.sin(angle)
        vertices.append((x, y))
    
    vertices.append(vertices[0])  # Close the star
    star = plt.Polygon(vertices, fill=True, color=color, alpha=0.7)
    ax.add_patch(star)

def draw_peacock(ax, center, size):
    """Draw a simplified peacock motif"""
    # Draw body
    body = plt.Circle(center, size/3, color='blue', fill=True, alpha=0.7)
    ax.add_patch(body)
    
    # Draw head
    head_center = (center[0], center[1] + size/3)
    head = plt.Circle(head_center, size/6, color='blue', fill=True, alpha=0.7)
    ax.add_patch(head)
    
    # Draw beak
    beak = plt.Polygon([(head_center[0], head_center[1] + size/6),
                       (head_center[0] + size/8, head_center[1]),
                       (head_center[0], head_center[1] - size/6)], 
                      fill=True, color='orange')
    ax.add_patch(beak)
    
    # Draw tail (simplified)
    for i in range(7):
        angle = -math.pi/2 + i * math.pi/6
        length = size * (0.5 + 0.2 * (i % 2))
        x = center[0] + length * math.cos(angle)
        y = center[1] - size/3 + length * math.sin(angle)
        
        # Draw tail feather
        feather = patches.Ellipse((x, y), size/5, size/10, 
                                angle=angle*180/math.pi, 
                                color='green', alpha=0.7)
        ax.add_patch(feather)

def draw_fish(ax, center, size):
    """Draw a simple fish symbol"""
    # Draw body
    body = patches.Ellipse(center, size*2, size, color='blue', fill=True, alpha=0.7)
    ax.add_patch(body)
    
    # Draw tail
    tail_points = [(center[0] - size, center[1]),
                  (center[0] - size*1.5, center[1] - size/2),
                  (center[0] - size*1.5, center[1] + size/2)]
    tail = plt.Polygon(tail_points, fill=True, color='blue', alpha=0.7)
    ax.add_patch(tail)
    
    # Draw eye
    eye = plt.Circle((center[0] + size/2, center[1]), size/5, color='black', fill=True)
    ax.add_patch(eye)

# Generate all kolam images
if __name__ == "__main__":
    print("Generating kolam images for all regional styles...")
    generate_all_kolams()
    print("All kolam images have been generated and saved!")