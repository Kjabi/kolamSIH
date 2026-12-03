import numpy as np
import matplotlib.pyplot as plt
import cv2
from matplotlib.path import Path
import matplotlib.patches as patches
from enum import Enum
import math
import random

class KolamType(Enum):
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

class KolamAnalyzer:
    def __init__(self):
        self.regional_patterns = self._load_regional_patterns()
        
    def _load_regional_patterns(self):
        """Load known regional kolam patterns with enhanced details"""
        patterns = {
            KolamType.TAMIL_NADU: {
                "symmetry": ["rotational", "reflectional", "bilateral"],
                "grid_type": ["square", "rectangular", "diagonal"],
                "common_patterns": ["pulli", "sikku", "neli", "chukkala", "kambi", "kodu"],
                "complexity": "medium_to_high",
                "dot_pattern": "grid",
                "common_motifs": ["peacock", "lotus", "swastika", "temple", "lamp", "fish"],
                "line_style": "curved_and_straight",
                "color_preference": ["white", "red", "yellow", "green"],
                "typical_size": "medium_to_large",
                "seasonal_variations": ["pongal", "diwali", "wedding", "daily"],
                "materials": ["rice_flour", "stone_powder", "chalk", "colored_powder"]
            },
            KolamType.KERALA: {
                "symmetry": ["reflectional", "circular", "radial"],
                "grid_type": ["circular", "square", "hexagonal"],
                "common_patterns": ["flower", "lamp", "peacock", "boat", "elephant", "temple"],
                "complexity": "medium",
                "dot_pattern": "circular",
                "common_motifs": ["onna", "pookalam", "ashtha", "mangalya", "nilavilakku"],
                "line_style": "highly_curved",
                "color_preference": ["yellow", "red", "green", "white", "multicolor"],
                "typical_size": "large",
                "seasonal_variations": ["onam", "vishu", "festival", "religious"],
                "materials": ["flower_petals", "colored_powder", "rice_flour", "dyes"]
            },
            KolamType.ANDHRA_PRADESH: {
                "symmetry": ["rotational", "reflectional", "bilateral"],
                "grid_type": ["square", "rectangular", "diamond"],
                "common_patterns": ["muggu", "geometric", "floral", "animal", "peacock"],
                "complexity": "low_to_medium",
                "dot_pattern": "grid",
                "common_motifs": ["sun", "moon", "swastika", "lotus", "parrot", "elephant"],
                "line_style": "straight_dominant",
                "color_preference": ["white", "red", "yellow", "green", "blue"],
                "typical_size": "medium",
                "seasonal_variations": ["sankranti", "ugadi", "festival", "daily"],
                "materials": ["rice_flour", "chalk", "limestone", "colored_sand"]
            },
            KolamType.KARNATAKA: {
                "symmetry": ["rotational", "radial", "bilateral"],
                "grid_type": ["square", "rectangular", "circular"],
                "common_patterns": ["rangoli", "geometric", "floral", "peacock", "elephant"],
                "complexity": "medium",
                "dot_pattern": "grid",
                "common_motifs": ["kamala", "chandra", "surya", "gopura", "shankha"],
                "line_style": "balanced_curved_straight",
                "color_preference": ["red", "yellow", "green", "white", "blue"],
                "typical_size": "medium_to_large",
                "seasonal_variations": ["ugadi", "dasara", "festival", "daily"],
                "materials": ["rice_flour", "colored_powder", "stone_powder", "flowers"]
            },
            KolamType.MAHARASHTRA: {
                "symmetry": ["reflectional", "bilateral", "radial"],
                "grid_type": ["square", "circular", "freeform"],
                "common_patterns": ["rangoli", "alpana", "geometric", "floral", "peacock"],
                "complexity": "high",
                "dot_pattern": "freeform",
                "common_motifs": ["diya", "lotus", "swastika", "conch", "elephant", "temple"],
                "line_style": "intricate_curves",
                "color_preference": ["red", "yellow", "green", "white", "orange"],
                "typical_size": "large",
                "seasonal_variations": ["diwali", "ganesh_chaturthi", "festival", "wedding"],
                "materials": ["colored_powder", "flowers", "rice_flour", "paints"]
            },
            KolamType.TELANGANA: {
                "symmetry": ["rotational", "reflectional", "bilateral"],
                "grid_type": ["square", "rectangular", "diamond"],
                "common_patterns": ["muggu", "geometric", "floral", "animal", "peacock"],
                "complexity": "medium",
                "dot_pattern": "grid",
                "common_motifs": ["sun", "moon", "swastika", "lotus", "parrot", "elephant"],
                "line_style": "straight_with_curves",
                "color_preference": ["white", "red", "yellow", "green", "blue"],
                "typical_size": "medium",
                "seasonal_variations": ["bathukamma", "bonalu", "festival", "daily"],
                "materials": ["rice_flour", "chalk", "limestone", "colored_sand"]
            },
            KolamType.GOA: {
                "symmetry": ["circular", "radial", "reflectional"],
                "grid_type": ["circular", "square", "freeform"],
                "common_patterns": ["floral", "geometric", "christian_symbols", "cross", "fish"],
                "complexity": "medium",
                "dot_pattern": "freeform",
                "common_motifs": ["lotus", "cross", "fish", "palm", "shell"],
                "line_style": "curved_dominant",
                "color_preference": ["white", "red", "yellow", "green", "blue"],
                "typical_size": "medium",
                "seasonal_variations": ["christmas", "easter", "festival", "religious"],
                "materials": ["rice_flour", "flowers", "colored_powder", "dyes"]
            },
            KolamType.GUJARAT: {
                "symmetry": ["reflectional", "rotational", "radial"],
                "grid_type": ["square", "circular", "mandala"],
                "common_patterns": ["rangoli", "geometric", "floral", "peacock", "swastika"],
                "complexity": "high",
                "dot_pattern": "grid",
                "common_motifs": ["diya", "swastika", "lotus", "conch", "elephant", "lion"],
                "line_style": "intricate_geometric",
                "color_preference": ["red", "yellow", "green", "white", "orange"],
                "typical_size": "large",
                "seasonal_variations": ["diwali", "navratri", "festival", "wedding"],
                "materials": ["colored_powder", "flowers", "rice_flour", "sand"]
            },
            KolamType.RAJASTHAN: {
                "symmetry": ["radial", "mandala", "circular"],
                "grid_type": ["circular", "square", "mandala"],
                "common_patterns": ["mandana", "geometric", "floral", "animal", "peacock"],
                "complexity": "high",
                "dot_pattern": "freeform",
                "common_motifs": ["peacock", "elephant", "camel", "lotus", "sun", "moon"],
                "line_style": "highly_intricate",
                "color_preference": ["red", "yellow", "green", "white", "blue", "multicolor"],
                "typical_size": "medium_to_large",
                "seasonal_variations": ["diwali", "holi", "festival", "wedding"],
                "materials": ["limestone", "red_ochre", "charcoal", "colored_powder"]
            }
        }
        return patterns

    def analyze_image(self, image_path):
        """Analyze a kolam image and extract its design principles"""
        # Load and preprocess image
        image_path='/Users/abisheek/Documents/my_python_projects/kolamSIH/sampleimg2.jpg'
        image = cv2.imread(image_path)
        if image is None:
            # Create a sample image if none provided
            self._create_sample_image(image_path)
            image = cv2.imread(image_path)
        
        # Convert to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Analyze the image
        analysis = {
            "regional_style": self._identify_regional_style(image_rgb),
            "symmetry_type": self._detect_symmetry(image_rgb),
            "grid_pattern": self._detect_grid_pattern(image_rgb),
            "design_complexity": self._assess_complexity(image_rgb),
            "color_pattern": self._analyze_colors(image_rgb),
            "mathematical_patterns": self._find_mathematical_patterns(image_rgb),
            "dot_configuration": self._analyze_dots(image_rgb)
        }
        
        return analysis
    
    def _create_sample_image(self, filename):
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
        plt.savefig(filename, dpi=300, bbox_inches='tight', facecolor='#fff9e6')
        plt.close()
    
    def _identify_regional_style(self, image):
        """Identify the regional style of the kolam using rule-based approach"""
        # Get image features
        symmetry = self._detect_symmetry(image)
        grid_pattern = self._detect_grid_pattern(image)
        complexity = self._assess_complexity(image)
        dot_config = self._analyze_dots(image)
        
        # Rule-based classification
        if "rotational" in str(symmetry) and dot_config["pattern"] == "grid":
            return KolamType.TAMIL_NADU
        elif "reflectional" in str(symmetry) and dot_config["pattern"] == "circular":
            return KolamType.KERALA
        elif grid_pattern == "square_grid" and complexity in ["low", "medium"]:
            return KolamType.ANDHRA_PRADESH
        elif "rotational" in str(symmetry) and complexity == "medium":
            return KolamType.KARNATAKA
        elif "reflectional" in str(symmetry) and complexity == "high":
            return KolamType.MAHARASHTRA
        else:
            return KolamType.UNKNOWN
    
    def _detect_symmetry(self, image):
        """Detect symmetry types in the kolam"""
        symmetry_types = []
        
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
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
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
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
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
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
        if len(image.shape) != 3:
            return {
                "dominant_colors": [[0, 0, 0]],
                "color_distribution": [1.0]
            }
        
        # Simple color analysis without K-means
        # Get average color
        avg_color = np.mean(image, axis=(0, 1)).astype(int)
        
        return {
            "dominant_colors": [avg_color.tolist()],
            "color_distribution": [1.0]
        }
    
    def _analyze_dots(self, image):
        """Analyze the dot configuration in the kolam"""
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        # Simple dot detection using thresholding
        _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Count circular contours as dots
        dot_count = 0
        for contour in contours:
            if self._is_circular(contour):
                dot_count += 1
        
        return {
            "dot_count": dot_count,
            "pattern": "grid" if dot_count > 4 else "random",
            "average_radius": 10  # Default value
        }
    
    def _is_circular(self, contour):
        """Check if a contour is circular"""
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        
        if perimeter == 0:
            return False
            
        circularity = 4 * np.pi * area / (perimeter * perimeter)
        return circularity > 0.7
    
    def _find_mathematical_patterns(self, image):
        """Find mathematical patterns in the kolam design"""
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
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
    
    def _check_fibonacci_pattern(self, contours):
        """Check for Fibonacci number patterns in contour counts or sizes"""
        if len(contours) in [1, 2, 3, 5, 8, 13, 21]:
            return {"found": True, "fibonacci_number": len(contours)}
        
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
        regional_style = self.design_principles.get("regional_style", KolamType.UNKNOWN)
        
        if regional_style == KolamType.TAMIL_NADU:
            self._draw_tamil_nadu_kolam(ax, size)
        elif regional_style == KolamType.KERALA:
            self._draw_kerala_kolam(ax, size)
        elif regional_style == KolamType.ANDHRA_PRADESH:
            self._draw_andhra_kolam(ax, size)
        elif regional_style == KolamType.KARNATAKA:
            self._draw_karnataka_kolam(ax, size)
        elif regional_style == KolamType.MAHARASHTRA:
            self._draw_maharashtra_kolam(ax, size)
        else:
            self._draw_generic_kolam(ax, size)
        
        ax.set_xlim(0, size)
        ax.set_ylim(0, size)
        ax.axis('off')
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='#fff9e6')
        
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
        
        if any("rotational" in s for s in symmetry):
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
    
    def _draw_andhra_kolam(self, ax, size):
        """Draw an Andhra Pradesh style kolam"""
        # Draw geometric patterns
        center = (size/2, size/2)
        
        # Draw concentric squares
        for i in range(1, 6):
            square_size = size * i / 6
            square = plt.Rectangle((center[0] - square_size/2, center[1] - square_size/2),
                                 square_size, square_size, fill=False, color='green', linewidth=2)
            ax.add_patch(square)
    
    def _draw_karnataka_kolam(self, ax, size):
        """Draw a Karnataka style kolam"""
        center = (size/2, size/2)
        
        # Draw star pattern
        for i in range(8):
            angle = i * np.pi / 4
            x = center[0] + size/3 * np.cos(angle)
            y = center[1] + size/3 * np.sin(angle)
            
            line = plt.Line2D([center[0], x], [center[1], y], color='blue', linewidth=2)
            ax.add_line(line)
    
    def _draw_maharashtra_kolam(self, ax, size):
        """Draw a Maharashtra style kolam"""
        # Draw intricate rangoli pattern
        center = (size/2, size/2)
        
        # Draw multiple circles with patterns
        for r in np.linspace(size/10, size/2, 6):
            circle = plt.Circle(center, r, fill=False, color='purple', linewidth=1)
            ax.add_patch(circle)
    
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
    
    # For demonstration, we'll create a sample image
    print("Creating sample kolam image for analysis...")
    sample_image_path = '/Users/abisheek/Documents/my_python_projects/kolamSIH/sampleimg.png'
    # Analyze the image
    print("Analyzing kolam image...")
    try:
        analysis = analyzer.analyze_image(sample_image_path)
        
        # Print analysis results
        print("\n=== KOLAM ANALYSIS RESULTS ===")
        print(f"Regional Style: {analysis['regional_style'].name}")
        print(f"Symmetry Type: {analysis['symmetry_type']}")
        print(f"Grid Pattern: {analysis['grid_pattern']}")
        print(f"Design Complexity: {analysis['design_complexity']}")
        print(f"Dot Configuration: {analysis['dot_configuration']}")
        print(f"Mathematical Patterns: {analysis['mathematical_patterns']}")
        
        # Recreate the kolam based on analysis
        print("\nRecreating kolam based on analysis...")
        recreator.load_design_principles(analysis)
        recreator.recreate_kolam("recreated_kolam1.png")
        
        print("Recreation complete! Check 'recreated_kolam.png'")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have OpenCV installed: pip install opencv-python")

if __name__ == "__main__":
    main()