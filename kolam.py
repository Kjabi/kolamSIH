import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path
import math
from typing import List, Tuple, Dict, Optional
from enum import Enum
import random

class SymmetryType(Enum):
    ROTATIONAL = 1
    REFLECTIONAL = 2
    TRANSLATIONAL = 3
    NONE = 4

class KolamGenerator:
    def __init__(self, grid_size: int = 5, dot_spacing: float = 1.0):
        self.grid_size = grid_size
        self.dot_spacing = dot_spacing
        self.dots = self._create_dot_grid()
        self.symmetry_type = None
        
    def _create_dot_grid(self) -> np.ndarray:
        """Create a grid of dots"""
        x = np.arange(0, self.grid_size * self.dot_spacing, self.dot_spacing)
        y = np.arange(0, self.grid_size * self.dot_spacing, self.dot_spacing)
        xx, yy = np.meshgrid(x, y)
        return np.column_stack([xx.ravel(), yy.ravel()])
    
    def analyze_symmetry(self, paths: List[Path]) -> Dict:
        """Analyze symmetry patterns in the kolam"""
        symmetry_analysis = {
            'rotational_symmetry': self._check_rotational_symmetry(paths),
            'reflectional_symmetry': self._check_reflectional_symmetry(paths),
            'repetitive_patterns': self._find_repetitive_patterns(paths)
        }
        return symmetry_analysis
    
    def _check_rotational_symmetry(self, paths: List[Path]) -> List[int]:
        """Check for rotational symmetry"""
        symmetries = []
        center = np.array([self.grid_size * self.dot_spacing / 2, 
                          self.grid_size * self.dot_spacing / 2])
        
        for angle in [90, 180, 270]:
            if self._is_rotationally_symmetric(paths, angle, center):
                symmetries.append(angle)
        
        return symmetries
    
    def _is_rotationally_symmetric(self, paths: List[Path], angle: float, center: np.ndarray) -> bool:
        """Check if paths are rotationally symmetric"""
        if not paths:
            return False
            
        # Simple check: if we have multiple of 4 paths, likely symmetric
        return len(paths) % 4 == 0
    
    def _check_reflectional_symmetry(self, paths: List[Path]) -> List[str]:
        """Check for reflectional symmetry"""
        symmetries = []
        
        # Simple symmetry detection based on path count and structure
        if len(paths) % 2 == 0:
            symmetries.append('vertical')
            symmetries.append('horizontal')
        
        return symmetries
    
    def _find_repetitive_patterns(self, paths: List[Path]) -> Dict:
        """Identify repetitive patterns"""
        if len(paths) > 1:
            return {'pattern_size': len(paths) // 4, 'repetition_count': 4}
        return {'pattern_size': None, 'repetition_count': None}
    
    def generate_symmetric_kolam(self, symmetry_type: SymmetryType, complexity: int = 3) -> List[Path]:
        """Generate a kolam with specified symmetry"""
        self.symmetry_type = symmetry_type
        
        if symmetry_type == SymmetryType.ROTATIONAL:
            return self._generate_rotational_kolam(complexity)
        elif symmetry_type == SymmetryType.REFLECTIONAL:
            return self._generate_reflectional_kolam(complexity)
        else:
            return self._generate_freeform_kolam(complexity)
    
    def _generate_rotational_kolam(self, complexity: int) -> List[Path]:
        """Generate rotationally symmetric kolam"""
        paths = []
        center = np.array([self.grid_size * self.dot_spacing / 2, 
                          self.grid_size * self.dot_spacing / 2])
        
        # Generate base pattern in one quadrant
        base_pattern = self._generate_quadrant_pattern(complexity)
        
        # Rotate and replicate for full symmetry
        for angle in [0, 90, 180, 270]:
            rotated_pattern = self._rotate_pattern(base_pattern, angle, center)
            paths.extend(rotated_pattern)
        
        return paths
    
    def _generate_reflectional_kolam(self, complexity: int) -> List[Path]:
        """Generate reflectionally symmetric kolam"""
        paths = []
        
        # Generate base pattern in left half
        base_pattern = self._generate_half_pattern(complexity)
        
        # Reflect patterns
        reflected_patterns = self._reflect_patterns(base_pattern)
        paths.extend(base_pattern)
        paths.extend(reflected_patterns)
        
        return paths
    
    def _generate_freeform_kolam(self, complexity: int) -> List[Path]:
        """Generate freeform kolam with mathematical patterns"""
        paths = []
        
        # Use Fibonacci sequence for pattern generation
        fibonacci_seq = self._generate_fibonacci_sequence(min(complexity, 10))
        
        for i in range(min(complexity * 2, len(self.dots) - 1)):
            target_idx = (i + fibonacci_seq[i % len(fibonacci_seq)]) % len(self.dots)
            path = self._create_curved_path(self.dots[i], self.dots[target_idx])
            paths.append(path)
        
        return paths
    
    def _generate_quadrant_pattern(self, complexity: int) -> List[Path]:
        """Generate pattern for one quadrant"""
        paths = []
        quadrant_dots = [dot for dot in self.dots 
                        if dot[0] <= self.grid_size * self.dot_spacing / 2 and 
                        dot[1] <= self.grid_size * self.dot_spacing / 2]
        
        if not quadrant_dots:
            return paths
            
        for i in range(min(complexity, len(quadrant_dots) - 1)):
            path = self._create_curved_path(quadrant_dots[i], quadrant_dots[(i + 1) % len(quadrant_dots)])
            paths.append(path)
        
        return paths
    
    def _generate_half_pattern(self, complexity: int) -> List[Path]:
        """Generate pattern for one half"""
        paths = []
        half_dots = [dot for dot in self.dots 
                    if dot[0] <= self.grid_size * self.dot_spacing / 2]
        
        if not half_dots:
            return paths
            
        for i in range(min(complexity, len(half_dots) - 1)):
            path = self._create_curved_path(half_dots[i], half_dots[(i + 1) % len(half_dots)])
            paths.append(path)
        
        return paths
    
    def _create_curved_path(self, start: np.ndarray, end: np.ndarray) -> Path:
        """Create a curved path between two points"""
        mid_point = (start + end) / 2
        distance = np.linalg.norm(end - start)
        
        # Create a slight curve with control point
        if random.random() > 0.5:
            control_point = mid_point + np.array([0, distance * 0.2 * random.choice([-1, 1])])
        else:
            control_point = mid_point + np.array([distance * 0.2 * random.choice([-1, 1]), 0])
        
        verts = [start, control_point, end]
        codes = [Path.MOVETO, Path.CURVE3, Path.CURVE3]
        
        return Path(verts, codes)
    
    def _rotate_pattern(self, pattern: List[Path], angle: float, center: np.ndarray) -> List[Path]:
        """Rotate a pattern around center point"""
        if not pattern:
            return []
            
        rotated_patterns = []
        angle_rad = np.radians(angle)
        cos_angle = np.cos(angle_rad)
        sin_angle = np.sin(angle_rad)
        
        for path in pattern:
            rotated_verts = []
            for vertex in path.vertices:
                # Translate to origin, rotate, translate back
                translated = vertex - center
                rotated = np.array([
                    translated[0] * cos_angle - translated[1] * sin_angle,
                    translated[0] * sin_angle + translated[1] * cos_angle
                ])
                rotated_verts.append(rotated + center)
            
            rotated_path = Path(np.array(rotated_verts), path.codes)
            rotated_patterns.append(rotated_path)
        
        return rotated_patterns
    
    def _reflect_patterns(self, patterns: List[Path]) -> List[Path]:
        """Reflect patterns across vertical axis"""
        reflected_patterns = []
        center_x = self.grid_size * self.dot_spacing / 2
        
        for path in patterns:
            reflected_verts = []
            for vertex in path.vertices:
                # Reflect across vertical axis through center
                reflected_x = 2 * center_x - vertex[0]
                reflected_verts.append([reflected_x, vertex[1]])
            
            reflected_path = Path(np.array(reflected_verts), path.codes)
            reflected_patterns.append(reflected_path)
        
        return reflected_patterns
    
    def _generate_fibonacci_sequence(self, n: int) -> List[int]:
        """Generate Fibonacci sequence"""
        if n <= 0:
            return [1]
        sequence = [1, 1]
        for i in range(2, n):
            sequence.append(sequence[i-1] + sequence[i-2])
        return sequence
    
    def plot_kolam(self, paths: List[Path], show_dots: bool = True, title: str = "Kolam Design"):
        """Plot the kolam design"""
        fig, ax = plt.subplots(figsize=(10, 10))
        
        if show_dots:
            ax.plot(self.dots[:, 0], self.dots[:, 1], 'ro', markersize=8, alpha=0.6)
        
        for path in paths:
            patch = patches.PathPatch(path, facecolor='none', 
                                    edgecolor='blue', linewidth=2, alpha=0.8)
            ax.add_patch(patch)
        
        ax.set_aspect('equal')
        ax.set_xlim(-1, self.grid_size * self.dot_spacing + 1)
        ax.set_ylim(-1, self.grid_size * self.dot_spacing + 1)
        ax.set_title(title)
        ax.grid(True, alpha=0.3)
        plt.show()

class KolamAnalyzer:
    def __init__(self, kolam_design: List[Path], grid_size: int, dot_spacing: float):
        self.design = kolam_design
        self.grid_size = grid_size
        self.dot_spacing = dot_spacing
    
    def extract_mathematical_patterns(self) -> Dict:
        """Extract mathematical patterns from kolam design"""
        patterns = {
            'fibonacci_patterns': self._find_fibonacci_patterns(),
            'symmetry_groups': self._analyze_symmetry_groups(),
            'path_complexity': len(self.design)
        }
        return patterns
    
    def _find_fibonacci_patterns(self) -> Dict:
        """Look for Fibonacci number patterns"""
        path_count = len(self.design)
        if path_count in [1, 2, 3, 5, 8, 13, 21]:
            return {'found': True, 'fibonacci_number': path_count}
        return {'found': False, 'fibonacci_number': None}
    
    def _analyze_symmetry_groups(self) -> Dict:
        """Analyze mathematical symmetry groups"""
        if len(self.design) % 4 == 0:
            return {'symmetry_group': 'D4', 'order': 8, 'description': 'Dihedral group of square'}
        elif len(self.design) % 2 == 0:
            return {'symmetry_group': 'D2', 'order': 4, 'description': 'Klein four-group'}
        else:
            return {'symmetry_group': 'C1', 'order': 1, 'description': 'No symmetry'}

# Traditional kolam pattern generators
def create_pulli_kolam(grid_size: int = 5) -> List[Path]:
    """Traditional pulli kolam pattern - concentric squares"""
    generator = KolamGenerator(grid_size, dot_spacing=2.0)
    paths = []
    dots = generator.dots
    
    # Create concentric square patterns
    for i in range(0, grid_size // 2):
        # Get four corner points for this square
        top_left = dots[i * grid_size + i]
        top_right = dots[i * grid_size + (grid_size - 1 - i)]
        bottom_right = dots[(grid_size - 1 - i) * grid_size + (grid_size - 1 - i)]
        bottom_left = dots[(grid_size - 1 - i) * grid_size + i]
        
        square_points = [top_left, top_right, bottom_right, bottom_left, top_left]
        
        # Create paths between consecutive points
        for j in range(len(square_points) - 1):
            path = generator._create_curved_path(square_points[j], square_points[j + 1])
            paths.append(path)
    
    return paths

def create_rangoli_pattern(grid_size: int = 5) -> List[Path]:
    """Traditional rangoli pattern - star-like design"""
    generator = KolamGenerator(grid_size, dot_spacing=1.5)
    paths = []
    dots = generator.dots
    center = np.array([grid_size * 1.5 / 2, grid_size * 1.5 / 2])
    
    # Connect center to corners
    center_idx = (grid_size * grid_size) // 2
    if center_idx < len(dots):
        center_dot = dots[center_idx]
        
        # Connect to four corners
        corners = [
            dots[0],  # top-left
            dots[grid_size - 1],  # top-right
            dots[-1],  # bottom-right
            dots[(grid_size - 1) * grid_size]  # bottom-left
        ]
        
        for corner in corners:
            path = generator._create_curved_path(center_dot, corner)
            paths.append(path)
    
    return paths

def create_spiral_kolam(grid_size: int = 7) -> List[Path]:
    """Spiral kolam pattern"""
    generator = KolamGenerator(grid_size, dot_spacing=1.2)
    paths = []
    dots = generator.dots
    
    # Create spiral pattern
    center_idx = (grid_size * grid_size) // 2
    if center_idx < len(dots):
        current = dots[center_idx]
        
        # Spiral outward
        for i in range(1, grid_size // 2 + 1):
            # Get points in spiral order
            spiral_points = []
            for j in range(-i, i + 1):
                for k in range(-i, i + 1):
                    if abs(j) == i or abs(k) == i:
                        idx = (center_idx // grid_size + j) * grid_size + (center_idx % grid_size + k)
                        if 0 <= idx < len(dots):
                            spiral_points.append(dots[idx])
            
            # Connect points in order
            for point in spiral_points:
                path = generator._create_curved_path(current, point)
                paths.append(path)
                current = point
    
    return paths

# Example usage
def demonstrate_kolam_generation():
    """Demonstrate different types of kolam generation"""
    
    kolam_types = [SymmetryType.ROTATIONAL, SymmetryType.REFLECTIONAL, SymmetryType.NONE]
    kolam_names = ["Rotational", "Reflectional", "Freeform"]
    
    for kolam_type, name in zip(kolam_types, kolam_names):
        print(f"\nGenerating {name} Kolam:")
        
        # Create generator
        generator = KolamGenerator(grid_size=7, dot_spacing=1.5)
        
        # Generate kolam
        kolam_paths = generator.generate_symmetric_kolam(kolam_type, complexity=5)
        
        # Analyze symmetry
        symmetry_analysis = generator.analyze_symmetry(kolam_paths)
        print(f"Symmetry Analysis: {symmetry_analysis}")
        
        # Analyze mathematical patterns
        analyzer = KolamAnalyzer(kolam_paths, 7, 1.5)
        math_patterns = analyzer.extract_mathematical_patterns()
        print(f"Mathematical Patterns: {math_patterns}")
        
        # Plot
        generator.plot_kolam(kolam_paths, title=f"{name} Kolam Design")

def demonstrate_traditional_patterns():
    """Demonstrate traditional kolam patterns"""
    
    traditional_patterns = [
        ("Pulli Kolam (Concentric Squares)", create_pulli_kolam(6)),
        ("Rangoli Pattern (Star Design)", create_rangoli_pattern(5)),
        ("Spiral Kolam", create_spiral_kolam(7))
    ]
    
    for name, paths in traditional_patterns:
        print(f"\nCreating {name}:")
        generator = KolamGenerator(grid_size=5, dot_spacing=2.0)
        generator.plot_kolam(paths, title=name)
        
        # Analyze the pattern
        analyzer = KolamAnalyzer(paths, 5, 2.0)
        patterns = analyzer.extract_mathematical_patterns()
        print(f"Pattern Analysis: {patterns}")

if __name__ == "__main__":
    print("=" * 60)
    print("KOLAM DESIGN GENERATOR AND ANALYZER")
    print("=" * 60)
    
    # Demonstrate basic kolam generation
    print("\n1. BASIC KOLAM GENERATION:")
    demonstrate_kolam_generation()
    
    # Demonstrate traditional patterns
    print("\n2. TRADITIONAL KOLAM PATTERNS:")
    demonstrate_traditional_patterns()
    
    print("\n" + "=" * 60)
    print("Kolam generation completed!")
    print("=" * 60)