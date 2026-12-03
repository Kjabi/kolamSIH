import numpy as np
import matplotlib.pyplot as plt
import cv2
import tensorflow as tf
from tensorflow import keras
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.path import Path
import matplotlib.patches as patches
from enum import Enum
import os
from PIL import Image
import json

class KolamType(Enum):
    TAMIL_NADU = 1
    KERALA = 2
    ANDHRA_PRADESH = 3
    KARNATAKA = 4
    MAHARASHTRA = 5
    UNKNOWN = 6

class KolamAnalyzer:
    def __init__(self):
        self.regional_patterns = self._load_regional_patterns()
        self.model = self._build_model()
        
    def _load_regional_patterns(self):
        """Load known regional kolam patterns"""
        patterns = {
            KolamType.TAMIL_NADU: {
                "symmetry": ["rotational", "reflectional"],
                "grid_type": ["square", "rectangular"],
                "common_patterns": ["pulli", "sikku", "neli"],
                "complexity": "medium_to_high"
            },
            KolamType.KERALA: {
                "symmetry": ["reflectional"],
                "grid_type": ["circular", "square"],
                "common_patterns": ["flower", "lamp", "peacock"],
                "complexity": "medium"
            },
            KolamType.ANDHRA_PRADESH: {
                "symmetry": ["rotational", "reflectional"],
                "grid_type": ["square"],
                "common_patterns": ["muggu", "geometric"],
                "complexity": "low_to_medium"
            },
            KolamType.KARNATAKA: {
                "symmetry": ["rotational"],
                "grid_type": ["square", "rectangular"],
                "common_patterns": ["rangoli", "geometric"],
                "complexity": "medium"
            },
            KolamType.MAHARASHTRA: {
                "symmetry": ["reflectional"],
                "grid_type": ["square"],
                "common_patterns": ["rangoli", "alpana"],
                "complexity": "high"
            }
        }
        return patterns

    def _build_model(self):
        """Build a simple CNN model for kolam classification"""
        model = keras.Sequential([
            keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(64, 64, 3)),
            keras.layers.MaxPooling2D((2, 2)),
            keras.layers.Conv2D(64, (3, 3), activation='relu'),
            keras.layers.MaxPooling2D((2, 2)),
            keras.layers.Conv2D(64, (3, 3), activation='relu'),
            keras.layers.Flatten(),
            keras.layers.Dense(64, activation='relu'),
            keras.layers.Dense(6, activation='softmax')  # 6 regions
        ])
        
        # In a real implementation, we would load pre-trained weights here
        return model

    def analyze_image(self, image_path):
        """Analyze a kolam image and extract its design principles"""
        # Load and preprocess image
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError("Could not load image")
        
        # Convert to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Analyze the image
        analysis = {
            "regional_style": self._identify_regional_style(image_rgb),
            "symmetry_type": self._detect_symmetry(image_rgb),
            "grid_pattern": self._detect_grid_pattern(image_rgb),
            "design_complexity": self._assess_complexity(image_rgb),
            "color_pattern": self._analyze_colors(image_rgb),
            "mathematical_patterns": self._find_mathematical_patterns(image_rgb)
        }
        
        return analysis
    
    def _identify_regional_style(self, image):
        """Identify the regional style of the kolam"""
        # Preprocess image for model
        processed_img = self._preprocess_image(image)
        
        # Predict region (in a real implementation, this would use a trained model)
        # For demonstration, we'll use a simple rule-based approach
        return self._rule_based_region_identification(image)
    
    def _rule_based_region_identification(self, image):
        """Rule-based approach to identify region"""
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        # Detect edges
        edges = cv2.Canny(gray, 50, 150)
        
        # Detect circles (common in some regional styles)
        circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, 1, 20,
                                  param1=50, param2=30, minRadius=5, maxRadius=100)
        
        # Analyze symmetry
        symmetry = self._detect_symmetry(image)
        
        # Rule-based classification
        if circles is not None and "rotational" in symmetry:
            return KolamType.TAMIL_NADU
        elif "reflectional" in symmetry and not "rotational" in symmetry:
            return KolamType.KERALA
        else:
            return KolamType.UNKNOWN
    
    def _detect_symmetry(self, image):
        """Detect symmetry types in the kolam"""
        symmetry_types = []
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        # Check for reflectional symmetry (vertical and horizontal)
        height, width = gray.shape
        vertical_flip = cv2.flip(gray, 1)
        horizontal_flip = cv2.flip(gray, 0)
        
        # Calculate similarity
        vert_similarity = np.sum(gray == vertical_flip) / (height * width)
        horz_similarity = np.sum(gray == horizontal_flip) / (height * width)
        
        if vert_similarity > 0.7:
            symmetry_types.append("reflectional_vertical")
        if horz_similarity > 0.7:
            symmetry_types.append("reflectional_horizontal")
        
        # Check for rotational symmetry
        for angle in [90, 180, 270]:
            rotated = self._rotate_image(gray, angle)
            rot_similarity = np.sum(gray == rotated) / (height * width)
            if rot_similarity > 0.7:
                symmetry_types.append(f"rotational_{angle}")
        
        return symmetry_types if symmetry_types else ["asymmetric"]
    
    def _detect_grid_pattern(self, image):
        """Detect the underlying grid pattern"""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        # Use Hough transform to detect lines
        edges = cv2.Canny(gray, 50, 150)
        lines = cv2.HoughLines(edges, 1, np.pi/180, threshold=100)
        
        if lines is not None:
            # Count lines in different orientations
            horizontal = 0
            vertical = 0
            diagonal = 0
            
            for line in lines:
                rho, theta = line[0]
                if np.isclose(theta, 0, atol=0.1) or np.isclose(theta, np.pi, atol=0.1):
                    vertical += 1
                elif np.isclose(theta, np.pi/2, atol=0.1):
                    horizontal += 1
                else:
                    diagonal += 1
            
            if horizontal > 5 and vertical > 5:
                return "square_grid"
            elif diagonal > 5:
                return "diagonal_grid"
        
        return "freeform"
    
    def _assess_complexity(self, image):
        """Assess the complexity of the kolam design"""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        # Calculate edge density as a complexity measure
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / (image.shape[0] * image.shape[1])
        
        if edge_density < 0.1:
            return "low"
        elif edge_density < 0.3:
            return "medium"
        else:
            return "high"
    
    def _analyze_colors(self, image):
        """Analyze the color pattern of the kolam"""
        # Reshape the image to be a list of pixels
        pixels = image.reshape(-1, 3)
        
        # Use K-means to find dominant colors
        kmeans = KMeans(n_clusters=5)
        kmeans.fit(pixels)
        
        # Get the dominant colors
        colors = kmeans.cluster_centers_.astype(int)
        color_counts = np.bincount(kmeans.labels_)
        
        return {
            "dominant_colors": colors.tolist(),
            "color_distribution": (color_counts / len(pixels)).tolist()
        }
    
    def _find_mathematical_patterns(self, image):
        """Find mathematical patterns in the kolam design"""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        # Find contours
        _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        patterns = {
            "fibonacci_pattern": self._check_fibonacci_pattern(contours),
            "geometric_patterns": self._find_geometric_shapes(contours),
            "symmetry_groups": self._identify_symmetry_groups(image)
        }
        
        return patterns
    
    def _rotate_image(self, image, angle):
        """Rotate image by given angle"""
        height, width = image.shape
        center = (width // 2, height // 2)
        
        rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(image, rotation_matrix, (width, height))
        
        return rotated
    
    def _preprocess_image(self, image, size=(64, 64)):
        """Preprocess image for model input"""
        resized = cv2.resize(image, size)
        normalized = resized / 255.0
        return np.expand_dims(normalized, axis=0)
    
    def _check_fibonacci_pattern(self, contours):
        """Check for Fibonacci number patterns in contour counts or sizes"""
        if len(contours) in [1, 2, 3, 5, 8, 13, 21]:
            return {"found": True, "fibonacci_number": len(contours)}
        
        # Check contour areas for Fibonacci ratios
        areas = [cv2.contourArea(cnt) for cnt in contours]
        areas.sort()
        
        for i in range(2, len(areas)):
            ratio = areas[i] / areas[i-1]
            if 1.5 < ratio < 1.7:  # Approximate golden ratio
                return {"found": True, "pattern": "golden_ratio"}
        
        return {"found": False}
    
    def _find_geometric_shapes(self, contours):
        """Identify geometric shapes in the contours"""
        shapes = []
        
        for contour in contours:
            # Approximate the contour
            epsilon = 0.04 * cv2.arcLength(contour, True)
            approx = cv2.approxPolyDP(contour, epsilon, True)
            
            # Classify the shape
            if len(approx) == 3:
                shapes.append("triangle")
            elif len(approx) == 4:
                shapes.append("rectangle")
            elif len(approx) > 4:
                shapes.append("circle" if self._is_circular(contour) else "polygon")
        
        return shapes
    
    def _is_circular(self, contour):
        """Check if a contour is circular"""
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        
        if perimeter == 0:
            return False
            
        circularity = 4 * np.pi * area / (perimeter * perimeter)
        return circularity > 0.7
    
    def _identify_symmetry_groups(self, image):
        """Identify mathematical symmetry groups"""
        symmetry = self._detect_symmetry(image)
        
        if "rotational_90" in symmetry and "reflectional_vertical" in symmetry:
            return "D4 (Dihedral group of order 8)"
        elif "rotational_180" in symmetry:
            return "C2 (Cyclic group of order 2)"
        elif "reflectional_vertical" in symmetry or "reflectional_horizontal" in symmetry:
            return "D1 (Dihedral group of order 2)"
        else:
            return "C1 (No symmetry)"

class KolamRecreator:
    def __init__(self):
        self.design_principles = {}
    
    def load_design_principles(self, analysis):
        """Load design principles from analysis"""
        self.design_principles = analysis
    
    def recreate_kolam(self, output_path=None, size=500):
        """Recreate a kolam based on the design principles"""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Set background
        ax.set_facecolor('#fff9e6')  # Light traditional background
        
        # Draw based on regional style and design principles
        if self.design_principles.get("regional_style") == KolamType.TAMIL_NADU:
            self._draw_tamil_nadu_kolam(ax, size)
        elif self.design_principles.get("regional_style") == KolamType.KERALA:
            self._draw_kerala_kolam(ax, size)
        else:
            self._draw_generic_kolam(ax, size)
        
        ax.set_xlim(0, size)
        ax.set_ylim(0, size)
        ax.axis('off')
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def _draw_tamil_nadu_kolam(self, ax, size):
        """Draw a Tamil Nadu style kolam"""
        # Draw dot grid
        grid_size = 7
        dot_spacing = size / (grid_size + 1)
        
        dots = []
        for i in range(1, grid_size + 1):
            for j in range(1, grid_size + 1):
                if (i % 2 == 1 and j % 2 == 1) or (i % 2 == 0 and j % 2 == 0):
                    dot = plt.Circle((j * dot_spacing, i * dot_spacing), 
                                    dot_spacing/15, color='black', fill=True)
                    ax.add_patch(dot)
                    dots.append((j * dot_spacing, i * dot_spacing))
        
        # Draw patterns based on symmetry
        symmetry = self.design_principles.get("symmetry_type", [])
        
        if "rotational_90" in symmetry:
            # Draw rotational pattern
            center = (size/2, size/2)
            self._draw_rotational_pattern(ax, center, dot_spacing, dots)
        else:
            # Draw reflectional pattern
            self._draw_reflectional_pattern(ax, size/2, dots)
    
    def _draw_kerala_kolam(self, ax, size):
        """Draw a Kerala style kolam"""
        # Draw flower-like pattern
        center = (size/2, size/2)
        radius = size/3
        
        # Draw central circle
        circle = plt.Circle(center, radius/5, color='red', fill=True, alpha=0.7)
        ax.add_patch(circle)
        
        # Draw petals
        for i in range(8):
            angle = i * np.pi / 4
            x = center[0] + radius * np.cos(angle)
            y = center[1] + radius * np.sin(angle)
            
            # Draw petal
            petal = self._create_petal(center, (x, y))
            ax.add_patch(petal)
    
    def _draw_generic_kolam(self, ax, size):
        """Draw a generic kolam based on design principles"""
        center = (size/2, size/2)
        
        # Draw based on complexity
        complexity = self.design_principles.get("design_complexity", "medium")
        
        if complexity == "high":
            self._draw_complex_pattern(ax, center, size)
        elif complexity == "medium":
            self._draw_medium_pattern(ax, center, size)
        else:
            self._draw_simple_pattern(ax, center, size)
    
    def _draw_rotational_pattern(self, ax, center, spacing, dots):
        """Draw a rotational pattern"""
        for angle in [0, 90, 180, 270]:
            # Rotate dots around center
            rotated_dots = []
            for dot in dots:
                dx = dot[0] - center[0]
                dy = dot[1] - center[1]
                
                # Rotate
                rad_angle = np.radians(angle)
                new_x = center[0] + dx * np.cos(rad_angle) - dy * np.sin(rad_angle)
                new_y = center[1] + dx * np.sin(rad_angle) + dy * np.cos(rad_angle)
                
                rotated_dots.append((new_x, new_y))
            
            # Connect dots
            for i in range(len(rotated_dots) - 1):
                line = plt.Line2D([rotated_dots[i][0], rotated_dots[i+1][0]],
                                 [rotated_dots[i][1], rotated_dots[i+1][1]],
                                 color='blue', linewidth=2)
                ax.add_line(line)
    
    def _draw_reflectional_pattern(self, ax, center_x, dots):
        """Draw a reflectional pattern"""
        # Reflect dots across vertical axis
        reflected_dots = [(2 * center_x - x, y) for x, y in dots]
        
        # Connect original dots
        for i in range(len(dots) - 1):
            line = plt.Line2D([dots[i][0], dots[i+1][0]],
                             [dots[i][1], dots[i+1][1]],
                             color='red', linewidth=2)
            ax.add_line(line)
        
        # Connect reflected dots
        for i in range(len(reflected_dots) - 1):
            line = plt.Line2D([reflected_dots[i][0], reflected_dots[i+1][0]],
                             [reflected_dots[i][1], reflected_dots[i+1][1]],
                             color='red', linewidth=2)
            ax.add_line(line)
    
    def _create_petal(self, center, tip):
        """Create a petal shape for flower kolams"""
        # Create a curved path for the petal
        verts = [
            center,
            ((center[0] + tip[0])/2, (center[1] + tip[1])/2 + 20),
            tip,
            ((center[0] + tip[0])/2, (center[1] + tip[1])/2 - 20),
            center
        ]
        
        codes = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CLOSEPOLY]
        
        path = Path(verts, codes)
        patch = patches.PathPatch(path, facecolor='green', alpha=0.5, edgecolor='darkgreen')
        
        return patch
    
    def _draw_complex_pattern(self, ax, center, size):
        """Draw a complex kolam pattern"""
        # Draw multiple concentric circles with patterns
        for r in np.linspace(size/10, size/2, 6):
            circle = plt.Circle(center, r, fill=False, color='black', linewidth=1)
            ax.add_patch(circle)
            
            # Draw patterns on the circle
            for i in range(12):
                angle = i * np.pi / 6
                x = center[0] + r * np.cos(angle)
                y = center[1] + r * np.sin(angle)
                
                # Draw small decorative elements
                if i % 2 == 0:
                    decor = plt.Circle((x, y), r/20, color='red', fill=True)
                else:
                    decor = plt.Rectangle((x - r/40, y - r/40), r/20, r/20, 
                                         color='blue', fill=True)
                ax.add_patch(decor)
    
    def _draw_medium_pattern(self, ax, center, size):
        """Draw a medium complexity kolam pattern"""
        # Draw a square grid with connecting lines
        grid_size = 5
        spacing = size / (grid_size + 1)
        
        # Draw dots
        for i in range(1, grid_size + 1):
            for j in range(1, grid_size + 1):
                dot = plt.Circle((j * spacing, i * spacing), spacing/20, 
                                color='black', fill=True)
                ax.add_patch(dot)
        
        # Connect dots in a pattern
        for i in range(1, grid_size):
            for j in range(1, grid_size):
                if (i + j) % 2 == 0:
                    # Draw diagonal lines
                    line = plt.Line2D([j * spacing, (j+1) * spacing],
                                     [i * spacing, (i+1) * spacing],
                                     color='green', linewidth=2)
                    ax.add_line(line)
    
    def _draw_simple_pattern(self, ax, center, size):
        """Draw a simple kolam pattern"""
        # Draw a simple cross pattern
        line1 = plt.Line2D([size/4, 3*size/4], [size/2, size/2], 
                          color='purple', linewidth=3)
        line2 = plt.Line2D([size/2, size/2], [size/4, 3*size/4], 
                          color='purple', linewidth=3)
        
        ax.add_line(line1)
        ax.add_line(line2)
        
        # Draw circles at ends
        for x, y in [(size/4, size/2), (3*size/4, size/2), 
                    (size/2, size/4), (size/2, 3*size/4)]:
            circle = plt.Circle((x, y), size/30, color='orange', fill=True)
            ax.add_patch(circle)

# Example usage
def main():
    # Initialize analyzer and recreator
    analyzer = KolamAnalyzer()
    recreator = KolamRecreator()
    
    # For demonstration, we'll create a sample image instead of loading one
    print("Creating sample kolam image for analysis...")
    create_sample_kolam_image("sample_kolam.png")
    
    # Analyze the image
    print("Analyzing kolam image...")
    try:
        analysis = analyzer.analyze_image("sample_kolam.png")
        
        # Print analysis results
        print("\n=== KOLAM ANALYSIS RESULTS ===")
        print(f"Regional Style: {analysis['regional_style'].name}")
        print(f"Symmetry Type: {analysis['symmetry_type']}")
        print(f"Grid Pattern: {analysis['grid_pattern']}")
        print(f"Design Complexity: {analysis['design_complexity']}")
        print(f"Mathematical Patterns: {analysis['mathematical_patterns']}")
        
        # Recreate the kolam based on analysis
        print("\nRecreating kolam based on analysis...")
        recreator.load_design_principles(analysis)
        recreator.recreate_kolam("recreated_kolam.png")
        
        print("Recreation complete! Check 'recreated_kolam.png'")
        
    except Exception as e:
        print(f"Error analyzing image: {e}")

def create_sample_kolam_image(filename):
    """Create a sample kolam image for demonstration"""
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_facecolor('#fff9e6')
    
    # Draw a sample Tamil Nadu style kolam
    center = (250, 250)
    
    # Draw dot grid
    grid_size = 7
    spacing = 500 / (grid_size + 1)
    
    dots = []
    for i in range(1, grid_size + 1):
        for j in range(1, grid_size + 1):
            if (i % 2 == 1 and j % 2 == 1) or (i % 2 == 0 and j % 2 == 0):
                dot = plt.Circle((j * spacing, i * spacing), spacing/15, color='black', fill=True)
                ax.add_patch(dot)
                dots.append((j * spacing, i * spacing))
    
    # Draw rotational pattern
    for angle in [0, 90, 180, 270]:
        rotated_dots = []
        for dot in dots:
            dx = dot[0] - center[0]
            dy = dot[1] - center[1]
            
            rad_angle = np.radians(angle)
            new_x = center[0] + dx * np.cos(rad_angle) - dy * np.sin(rad_angle)
            new_y = center[1] + dx * np.sin(rad_angle) + dy * np.cos(rad_angle)
            
            rotated_dots.append((new_x, new_y))
        
        # Connect dots
        for i in range(len(rotated_dots) - 1):
            line = plt.Line2D([rotated_dots[i][0], rotated_dots[i+1][0]],
                             [rotated_dots[i][1], rotated_dots[i+1][1]],
                             color='blue', linewidth=2)
            ax.add_line(line)
    
    ax.set_xlim(0, 500)
    ax.set_ylim(0, 500)
    ax.axis('off')
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    main()