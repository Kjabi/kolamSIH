import numpy as np
import matplotlib.pyplot as plt
import cv2
from matplotlib.path import Path
import matplotlib.patches as patches
from enum import Enum
import math
import random
import time
from sklearn.cluster import KMeans
from scipy import ndimage
from scipy.spatial import distance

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
                "materials": ["rice_flour", "stone_powder", "chalk", "colored_powder"],
                "weight": 0.95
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
                "materials": ["flower_petals", "colored_powder", "rice_flour", "dyes"],
                "weight": 0.90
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
                "materials": ["rice_flour", "chalk", "limestone", "colored_sand"],
                "weight": 0.85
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
                "materials": ["rice_flour", "colored_powder", "stone_powder", "flowers"],
                "weight": 0.88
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
                "materials": ["colored_powder", "flowers", "rice_flour", "paints"],
                "weight": 0.92
            }
        }
        return patterns

    def analyze_image(self, image_path):
        """Analyze a kolam image and extract its design principles"""
        start_time = time.time()
        
        # =====================================================================
        # HIGHLIGHTED: REPLACE THIS PATH WITH YOUR IMAGE PATH
        image_path = '/Users/abisheek/Documents/my_python_projects/kolamSIH/sampleimg2.jpg'
        # =====================================================================
        
        # Load and preprocess image
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Could not load image from path: {image_path}")
        
        # Convert to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Resize for faster processing while maintaining aspect ratio
        max_dim = 512
        height, width = image_rgb.shape[:2]
        if max(height, width) > max_dim:
            scale = max_dim / max(height, width)
            new_width = int(width * scale)
            new_height = int(height * scale)
            image_rgb = cv2.resize(image_rgb, (new_width, new_height))
        
        # Analyze the image
        analysis = self._parallel_analysis(image_rgb)
        
        # Add timing information
        analysis["processing_time"] = time.time() - start_time
        
        # Add detailed explanation for the classification
        analysis["classification_explanation"] = self._explain_classification(analysis)
        
        return analysis
    
    def _explain_classification(self, analysis):
        """Provide a detailed explanation of the classification result"""
        explanation = []
        
        if analysis["regional_style"] == KolamType.UNKNOWN:
            explanation.append("The kolam was classified as UNKNOWN because:")
            
            # Check symmetry
            if "asymmetric" in analysis["symmetry_type"]:
                explanation.append("- No strong symmetry patterns were detected")
            else:
                explanation.append(f"- Symmetry type: {analysis['symmetry_type']}")
            
            # Check grid pattern
            if analysis["grid_pattern"] == "freeform":
                explanation.append("- No clear grid pattern was detected (freeform design)")
            else:
                explanation.append(f"- Grid pattern: {analysis['grid_pattern']}")
            
            # Check dots
            if analysis["dot_configuration"]["dot_count"] == 0:
                explanation.append("- No dots were detected in the kolam")
            else:
                explanation.append(f"- Dot pattern: {analysis['dot_configuration']['pattern']} with {analysis['dot_configuration']['dot_count']} dots")
            
            # Check complexity
            explanation.append(f"- Complexity level: {analysis['design_complexity']}")
            
            # Provide suggestions
            explanation.append("\nSuggestions for better classification:")
            explanation.append("- Ensure the kolam has clear geometric patterns")
            explanation.append("- Include dots or grid patterns for regional identification")
            explanation.append("- Use higher contrast between design and background")
            
        else:
            explanation.append(f"The kolam was classified as {analysis['regional_style'].name} because:")
            explanation.append(f"- Symmetry type: {analysis['symmetry_type']}")
            explanation.append(f"- Grid pattern: {analysis['grid_pattern']}")
            explanation.append(f"- Complexity level: {analysis['design_complexity']}")
            explanation.append(f"- Dot pattern: {analysis['dot_configuration']['pattern']}")
        
        return explanation
    
    def _parallel_analysis(self, image_rgb):
        """Perform parallel analysis of different image aspects"""
        from concurrent.futures import ThreadPoolExecutor
        
        with ThreadPoolExecutor() as executor:
            # Submit analysis tasks
            symmetry_future = executor.submit(self._detect_symmetry, image_rgb)
            grid_future = executor.submit(self._detect_grid_pattern, image_rgb)
            complexity_future = executor.submit(self._assess_complexity, image_rgb)
            color_future = executor.submit(self._analyze_colors, image_rgb)
            dots_future = executor.submit(self._analyze_dots, image_rgb)
            math_future = executor.submit(self._find_mathematical_patterns, image_rgb)
            
            # Get results
            symmetry_type = symmetry_future.result()
            grid_pattern = grid_future.result()
            design_complexity = complexity_future.result()
            color_pattern = color_future.result()
            dot_configuration = dots_future.result()
            mathematical_patterns = math_future.result()
        
        # Identify regional style based on all features
        regional_style = self._identify_regional_style_advanced(
            image_rgb, symmetry_type, grid_pattern, design_complexity, 
            dot_configuration, color_pattern
        )
        
        return {
            "regional_style": regional_style,
            "symmetry_type": symmetry_type,
            "grid_pattern": grid_pattern,
            "design_complexity": design_complexity,
            "color_pattern": color_pattern,
            "mathematical_patterns": mathematical_patterns,
            "dot_configuration": dot_configuration
        }
    
    def _identify_regional_style_advanced(self, image, symmetry, grid, complexity, dots, colors):
        """Advanced regional style identification using multiple features"""
        # Convert image to grayscale for feature extraction
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        # Extract additional features
        texture_features = self._extract_texture_features(gray)
        shape_features = self._extract_shape_features(gray)
        
        # Calculate scores for each regional style
        scores = {}
        for region, pattern in self.regional_patterns.items():
            score = 0
            total_weight = 0
            
            # Symmetry matching
            sym_score = self._match_symmetry(symmetry, pattern["symmetry"])
            score += sym_score * 0.3
            total_weight += 0.3
            
            # Grid pattern matching
            grid_score = 1.0 if grid in pattern["grid_type"] else 0.2
            score += grid_score * 0.2
            total_weight += 0.2
            
            # Complexity matching
            comp_score = self._match_complexity(complexity, pattern["complexity"])
            score += comp_score * 0.15
            total_weight += 0.15
            
            # Dot pattern matching
            dot_score = self._match_dot_pattern(dots["pattern"], pattern["dot_pattern"])
            score += dot_score * 0.1
            total_weight += 0.1
            
            # Texture and shape features
            texture_score = self._match_texture(texture_features, region)
            score += texture_score * 0.15
            total_weight += 0.15
            
            # Regional weight adjustment
            score *= pattern.get("weight", 1.0)
            
            scores[region] = score / total_weight if total_weight > 0 else 0
        
        # Return the region with highest score if it meets threshold
        best_match = max(scores, key=scores.get)
        return best_match if scores[best_match] > 0.6 else KolamType.UNKNOWN
    
    def _extract_texture_features(self, gray_image):
        """Extract texture features using GLCM"""
        from skimage.feature import graycomatrix, graycoprops
        
        # Calculate GLCM
        glcm = graycomatrix(gray_image, [1], [0], symmetric=True, normed=True)
        
        # Calculate texture properties
        features = {
            "contrast": graycoprops(glcm, 'contrast')[0, 0],
            "dissimilarity": graycoprops(glcm, 'dissimilarity')[0, 0],
            "homogeneity": graycoprops(glcm, 'homogeneity')[0, 0],
            "energy": graycoprops(glcm, 'energy')[0, 0],
            "correlation": graycoprops(glcm, 'correlation')[0, 0]
        }
        
        return features
    
    def _extract_shape_features(self, gray_image):
        """Extract shape features from the image"""
        # Threshold image
        _, thresh = cv2.threshold(gray_image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Find contours
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return {"circularity": 0, "rectangularity": 0, "complexity": 0}
        
        # Get largest contour
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Calculate shape features
        area = cv2.contourArea(largest_contour)
        perimeter = cv2.arcLength(largest_contour, True)
        
        # Circularity
        circularity = (4 * np.pi * area) / (perimeter ** 2) if perimeter > 0 else 0
        
        # Rectangularity
        _, (w, h), _ = cv2.minAreaRect(largest_contour)
        rect_area = w * h
        rectangularity = area / rect_area if rect_area > 0 else 0
        
        # Complexity (compactness)
        complexity = (perimeter ** 2) / area if area > 0 else 0
        
        return {
            "circularity": circularity,
            "rectangularity": rectangularity,
            "complexity": complexity
        }
    
    def _match_symmetry(self, detected_symmetry, regional_symmetry):
        """Match detected symmetry with regional symmetry patterns"""
        score = 0
        for sym in detected_symmetry:
            for reg_sym in regional_symmetry:
                if reg_sym in sym:
                    score += 0.5
                    break
        return min(1.0, score)
    
    def _match_complexity(self, detected_complexity, regional_complexity):
        """Match complexity levels"""
        complexity_map = {
            "low": 0.2,
            "low_to_medium": 0.4,
            "medium": 0.6,
            "medium_to_high": 0.8,
            "high": 1.0
        }
        
        detected_score = complexity_map.get(detected_complexity, 0.5)
        regional_score = complexity_map.get(regional_complexity, 0.5)
        
        return 1.0 - abs(detected_score - regional_score)
    
    def _match_dot_pattern(self, detected_pattern, regional_pattern):
        """Match dot patterns"""
        if detected_pattern == regional_pattern:
            return 1.0
        elif "grid" in detected_pattern and "grid" in regional_pattern:
            return 0.8
        else:
            return 0.2
    
    def _match_texture(self, texture_features, region):
        """Match texture features with regional patterns"""
        # Define expected texture profiles for each region
        texture_profiles = {
            KolamType.TAMIL_NADU: {"contrast": 0.6, "homogeneity": 0.7},
            KolamType.KERALA: {"contrast": 0.4, "homogeneity": 0.8},
            KolamType.ANDHRA_PRADESH: {"contrast": 0.7, "homogeneity": 0.6},
            KolamType.KARNATAKA: {"contrast": 0.5, "homogeneity": 0.7},
            KolamType.MAHARASHTRA: {"contrast": 0.8, "homogeneity": 0.5}
        }
        
        profile = texture_profiles.get(region, {"contrast": 0.5, "homogeneity": 0.5})
        
        contrast_diff = abs(texture_features["contrast"] - profile["contrast"])
        homogeneity_diff = abs(texture_features["homogeneity"] - profile["homogeneity"])
        
        return 1.0 - (contrast_diff + homogeneity_diff) / 2
    
    def _detect_symmetry(self, image):
        """Enhanced symmetry detection with multiple methods"""
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        symmetry_types = []
        height, width = gray.shape
        
        # Method 1: Direct pixel comparison
        vertical_flip = cv2.flip(gray, 1)
        horizontal_flip = cv2.flip(gray, 0)
        
        vert_similarity = np.sum(gray == vertical_flip) / (height * width)
        horz_similarity = np.sum(gray == horizontal_flip) / (height * width)
        
        if vert_similarity > 0.75:
            symmetry_types.append("reflectional_vertical")
        if horz_similarity > 0.75:
            symmetry_types.append("reflectional_horizontal")
        
        # Method 2: Check rotational symmetry
        for angle in [90, 180, 270]:
            rotated = self._rotate_image(gray, angle)
            rot_similarity = np.sum(gray == rotated) / (height * width)
            if rot_similarity > 0.7:
                symmetry_types.append(f"rotational_{angle}")
        
        return symmetry_types if symmetry_types else ["asymmetric"]
    
    def _detect_grid_pattern(self, image):
        """Enhanced grid pattern detection"""
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        # Use Hough transform for line detection
        edges = cv2.Canny(gray, 50, 150)
        lines = cv2.HoughLines(edges, 1, np.pi/180, threshold=50)
        
        if lines is None:
            return "freeform"
        
        # Count lines in different orientations
        angle_bins = np.zeros(18)  # 10-degree bins
        
        for line in lines:
            rho, theta = line[0]
            degrees = np.degrees(theta) % 180
            bin_idx = int(degrees / 10)
            angle_bins[bin_idx] += 1
        
        # Check for grid patterns
        dominant_bins = np.where(angle_bins > np.max(angle_bins) * 0.7)[0]
        
        if len(dominant_bins) == 2 and abs(dominant_bins[0] - dominant_bins[1]) == 9:
            return "square_grid"
        elif len(dominant_bins) == 1 and dominant_bins[0] in [0, 9]:
            return "line_grid"
        else:
            return "freeform"
    
    def _assess_complexity(self, image):
        """Enhanced complexity assessment"""
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        # Multiple complexity measures
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / (image.shape[0] * image.shape[1])
        
        # Entropy
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        hist = hist / hist.sum()
        entropy = -np.sum(hist * np.log2(hist + 1e-10))
        
        # Combined complexity score
        complexity_score = (edge_density * 0.4 + entropy / 8 * 0.3 + 0.3)
        
        if complexity_score < 0.3:
            return "low"
        elif complexity_score < 0.6:
            return "medium"
        else:
            return "high"
    
    def _analyze_colors(self, image):
        """Enhanced color analysis with K-means clustering"""
        if len(image.shape) != 3:
            return {
                "dominant_colors": [[0, 0, 0]],
                "color_distribution": [1.0],
                "color_variance": 0
            }
        
        # Reshape image to list of pixels
        pixels = image.reshape(-1, 3)
        
        # Use K-means to find dominant colors
        kmeans = KMeans(n_clusters=min(5, len(pixels)), random_state=42, n_init=10)
        kmeans.fit(pixels)
        
        # Get dominant colors and their distribution
        dominant_colors = kmeans.cluster_centers_.astype(int)
        color_distribution = np.bincount(kmeans.labels_) / len(kmeans.labels_)
        
        # Calculate color variance
        color_variance = np.var(pixels, axis=0).mean()
        
        return {
            "dominant_colors": dominant_colors.tolist(),
            "color_distribution": color_distribution.tolist(),
            "color_variance": color_variance
        }
    
    def _analyze_dots(self, image):
        """Enhanced dot analysis with morphological operations"""
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        # Adaptive thresholding for better dot detection
        binary = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                     cv2.THRESH_BINARY, 11, 2)
        
        # Morphological operations to enhance dots
        kernel = np.ones((3, 3), np.uint8)
        binary = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
        binary = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Filter circular contours
        dots = []
        for contour in contours:
            if self._is_circular(contour):
                dots.append(contour)
        
        # Analyze dot pattern
        if len(dots) >= 4:
            # Check if dots form a grid
            centers = [self._contour_center(c) for c in dots]
            if self._is_grid_pattern(centers):
                pattern = "grid"
            else:
                pattern = "circular" if self._is_circular_pattern(centers) else "random"
        else:
            pattern = "random"
        
        return {
            "dot_count": len(dots),
            "pattern": pattern,
            "average_radius": np.mean([np.sqrt(cv2.contourArea(c) / np.pi) for c in dots]) if dots else 0
        }
    
    def _is_grid_pattern(self, points):
        """Check if points form a grid pattern"""
        if len(points) < 4:
            return False
        
        # Calculate distances between all points
        dists = distance.cdist(points, points)
        np.fill_diagonal(dists, np.inf)  # Ignore self-distances
        
        # Find common distances (potential grid spacing)
        min_dists = np.min(dists, axis=1)
        common_dist = np.median(min_dists)
        
        # Check if points align in rows and columns
        points_arr = np.array(points)
        x_coords = points_arr[:, 0]
        y_coords = points_arr[:, 1]
        
        # Check for regular spacing
        x_unique = np.unique(np.round(x_coords / common_dist)) * common_dist
        y_unique = np.unique(np.round(y_coords / common_dist)) * common_dist
        
        return len(x_unique) * len(y_unique) >= len(points) * 0.8
    
    def _is_circular_pattern(self, points):
        """Check if points form a circular pattern"""
        if len(points) < 5:
            return False
        
        # Fit circle to points
        points_arr = np.array(points)
        center = np.mean(points_arr, axis=0)
        radii = np.linalg.norm(points_arr - center, axis=1)
        
        # Check if radii are similar
        radius_std = np.std(radii)
        return radius_std / np.mean(radii) < 0.3
    
    def _contour_center(self, contour):
        """Calculate center of contour"""
        M = cv2.moments(contour)
        if M["m00"] != 0:
            return (M["m10"] / M["m00"], M["m01"] / M["m00"])
        else:
            return (0, 0)
    
    def _is_circular(self, contour):
        """Check if a contour is circular"""
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        
        if perimeter == 0:
            return False
            
        circularity = 4 * np.pi * area / (perimeter * perimeter)
        return circularity > 0.7
    
    def _find_mathematical_patterns(self, image):
        """Enhanced mathematical pattern detection"""
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        # Find contours
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Check for Fibonacci patterns
        fib_pattern = self._check_fibonacci_pattern(contours)
        
        # Check for golden ratio
        golden_ratio = self._check_golden_ratio(contours)
        
        # Check for geometric progressions
        geo_pattern = self._check_geometric_progression(contours)
        
        # Identify symmetry groups
        symmetry_groups = self._identify_symmetry_groups(image)
        
        return {
            "fibonacci_pattern": fib_pattern,
            "golden_ratio": golden_ratio,
            "geometric_progression": geo_pattern,
            "symmetry_groups": symmetry_groups
        }
    
    def _check_golden_ratio(self, contours):
        """Check for golden ratio (1:1.618) in contour dimensions"""
        golden_ratio = 1.618
        tolerance = 0.1
        
        for contour in contours:
            # Get bounding rectangle
            x, y, w, h = cv2.boundingRect(contour)
            
            if w > 0 and h > 0:
                ratio = max(w/h, h/w)
                if abs(ratio - golden_ratio) < tolerance:
                    return {"found": True, "ratio": ratio}
        
        return {"found": False}
    
    def _check_geometric_progression(self, contours):
        """Check for geometric progression in contour areas"""
        if len(contours) < 3:
            return {"found": False}
        
        # Get contour areas
        areas = [cv2.contourArea(c) for c in contours]
        areas.sort()
        
        # Check ratios between consecutive areas
        ratios = []
        for i in range(1, len(areas)):
            if areas[i-1] > 0:
                ratios.append(areas[i] / areas[i-1])
        
        if len(ratios) >= 2:
            ratio_std = np.std(ratios)
            if ratio_std / np.mean(ratios) < 0.2:  # Consistent ratio
                return {"found": True, "common_ratio": np.mean(ratios)}
        
        return {"found": False}
    
    def _rotate_image(self, image, angle):
        """Rotate image by given angle"""
        height, width = image.shape
        center = (width // 2, height // 2)
        
        rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(image, rotation_matrix, (width, height))
        
        return rotated
    
    def _check_fibonacci_pattern(self, contours):
        """Check for Fibonacci number patterns"""
        fib_numbers = [1, 2, 3, 5, 8, 13, 21, 34]
        
        if len(contours) in fib_numbers:
            return {"found": True, "fibonacci_number": len(contours)}
        
        return {"found": False}
    
    def _identify_symmetry_groups(self, image):
        """Identify mathematical symmetry groups"""
        symmetry = self._detect_symmetry(image)
        
        if "rotational_90" in symmetry and ("reflectional_vertical" in symmetry or "reflectional_horizontal" in symmetry):
            return "D4 (Dihedral group of order 8)"
        elif "rotational_180" in symmetry:
            return "C2 (Cyclic group of order 2)"
        elif "reflectional_vertical" in symmetry or "reflectional_horizontal" in symmetry:
            return "D1 (Dihedral group of order 2)"
        else:
            return "C1 (No symmetry)"

# Example usage with highlighted image path
def main():
    # Initialize analyzer
    analyzer = KolamAnalyzer()
    
    # =====================================================================
    # HIGHLIGHTED: REPLACE THIS PATH WITH YOUR IMAGE PATH
    image_path = '/Users/abisheek/Documents/my_python_projects/kolamSIH/ChatGPT Image Sep 21, 2025, 01_00_54 PM.png'
    # =====================================================================
    
    try:
        # Analyze the image
        print("Analyzing kolam image...")
        analysis = analyzer.analyze_image(image_path)
        
        # Print results
        print("\n=== ENHANCED KOLAM ANALYSIS RESULTS ===")
        print(f"Regional Style: {analysis['regional_style'].name}")
        print(f"Symmetry Type: {analysis['symmetry_type']}")
        print(f"Grid Pattern: {analysis['grid_pattern']}")
        print(f"Design Complexity: {analysis['design_complexity']}")
        print(f"Dot Count: {analysis['dot_configuration']['dot_count']}")
        print(f"Dot Pattern: {analysis['dot_configuration']['pattern']}")
        print(f"Processing Time: {analysis.get('processing_time', 'N/A'):.2f} seconds")
        
        # Detailed color information
        print("\nColor Analysis:")
        colors = analysis['color_pattern']['dominant_colors']
        distributions = analysis['color_pattern']['color_distribution']
        for i, (color, dist) in enumerate(zip(colors, distributions)):
            print(f"  Color {i+1}: RGB{tuple(color)}, Distribution: {dist:.2f}")
        
        # Mathematical patterns
        print("\nMathematical Patterns:")
        for pattern, value in analysis['mathematical_patterns'].items():
            print(f"  {pattern}: {value}")
        
        # Classification explanation
        print("\nClassification Explanation:")
        for line in analysis['classification_explanation']:
            print(f"  {line}")
            
    except Exception as e:
        print(f"Error analyzing image: {e}")
        print("Please check the image path and ensure OpenCV is installed.")

if __name__ == "__main__":
    main()