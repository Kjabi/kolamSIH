import numpy as np
import matplotlib.pyplot as plt
import cv2
import os
import joblib
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from skimage.feature import hog
from enum import Enum
import time

class KolamType(Enum):
    TAMIL_NADU = 1
    KERALA = 2
    ANDHRA_PRADESH = 3
    KARNATAKA = 4
    MAHARASHTRA = 5
    UNKNOWN = 6

class KolamAnalyzer:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.class_names = ["Tamil Nadu", "Kerala", "Andhra Pradesh", "Karnataka", "Maharashtra", "Unknown"]
        self._load_or_train_model()
    
    def _load_or_train_model(self):
        """Load pre-trained model or train a new one"""
        model_path = 'kolam_svm_model.pkl'
        
        if os.path.exists(model_path):
            try:
                self.model = joblib.load(model_path)
                print("Loaded pre-trained model")
                return
            except:
                print("Could not load pre-trained model")
        
        # Train a simple model (in real application, you'd use a proper dataset)
        print("Training a simple model for demonstration...")
        self._train_demo_model()
    
    def _train_demo_model(self):
        """Train a simple demo model"""
        # This is a simplified demo - in practice, you'd use a real dataset
        from sklearn.datasets import make_classification
        
        # Create dummy features for demonstration
        X, y = make_classification(n_samples=100, n_features=50, n_informative=45,
                                  n_redundant=5, n_classes=5, random_state=42)
        
        self.model = make_pipeline(StandardScaler(), SVC(kernel='rbf', probability=True))
        self.model.fit(X, y)
        
        # Save the model for future use
        joblib.dump(self.model, 'kolam_svm_model.pkl')
    
    def extract_features(self, image_path):
        """Extract HOG features from image"""
        try:
            image = cv2.imread(image_path)
            if image is None:
                return None
            
            # Resize image
            image = cv2.resize(image, (128, 128))
            
            # Convert to grayscale
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Extract HOG features
            features = hog(gray, orientations=9, pixels_per_cell=(8, 8),
                          cells_per_block=(2, 2), transform_sqrt=True, block_norm='L2-Hys')
            
            return features
        except Exception as e:
            print(f"Error extracting features: {e}")
            return None
    
    def analyze_image(self, image_path):
        """Analyze a kolam image using machine learning"""
        start_time = time.time()
        
        # Extract features
        features = self.extract_features(image_path)
        if features is None:
            return {
                "regional_style": KolamType.UNKNOWN,
                "confidence": 0.0,
                "symmetry_type": ["unknown"],
                "design_complexity": "unknown",
                "processing_time": time.time() - start_time,
                "error": "Could not extract features from image"
            }
        
        # Make prediction
        try:
            # Reshape for single sample
            features = features.reshape(1, -1)
            
            # Predict
            prediction = self.model.predict(features)[0]
            probabilities = self.model.predict_proba(features)[0]
            
            # Get confidence
            confidence = np.max(probabilities)
            
            # Additional analysis
            symmetry_type = self._detect_symmetry(image_path)
            complexity = self._assess_complexity(image_path)
            
            processing_time = time.time() - start_time
            
            return {
                "regional_style": KolamType(prediction + 1),  # +1 because enum starts at 1
                "confidence": confidence,
                "symmetry_type": symmetry_type,
                "design_complexity": complexity,
                "processing_time": processing_time,
                "all_probabilities": probabilities
            }
            
        except Exception as e:
            print(f"Error during prediction: {e}")
            return {
                "regional_style": KolamType.UNKNOWN,
                "confidence": 0.0,
                "symmetry_type": ["unknown"],
                "design_complexity": "unknown",
                "processing_time": time.time() - start_time,
                "error": str(e)
            }
    
    def _detect_symmetry(self, image_path):
        """Detect symmetry in the image"""
        try:
            image = cv2.imread(image_path)
            if image is None:
                return ["unknown"]
            
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            symmetry_types = []
            
            # Check vertical symmetry
            height, width = gray.shape
            left_half = gray[:, :width//2]
            right_half = gray[:, width//2:]
            right_half_flipped = cv2.flip(right_half, 1)
            
            vert_similarity = np.sum(left_half == right_half_flipped) / left_half.size
            if vert_similarity > 0.7:
                symmetry_types.append("reflectional_vertical")
            
            # Check horizontal symmetry
            top_half = gray[:height//2, :]
            bottom_half = gray[height//2:, :]
            bottom_half_flipped = cv2.flip(bottom_half, 0)
            
            horz_similarity = np.sum(top_half == bottom_half_flipped) / top_half.size
            if horz_similarity > 0.7:
                symmetry_types.append("reflectional_horizontal")
            
            return symmetry_types if symmetry_types else ["asymmetric"]
        except:
            return ["unknown"]
    
    def _assess_complexity(self, image_path):
        """Assess complexity of the kolam"""
        try:
            image = cv2.imread(image_path)
            if image is None:
                return "unknown"
            
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 50, 150)
            edge_density = np.sum(edges > 0) / gray.size
            
            if edge_density < 0.1:
                return "low"
            elif edge_density < 0.3:
                return "medium"
            else:
                return "high"
        except:
            return "unknown"

# Example usage
def main():
    # Initialize analyzer
    analyzer = KolamAnalyzer()
    
    # =====================================================================
    # HIGHLIGHTED: REPLACE THIS PATH WITH YOUR IMAGE PATH
    image_path = '/Users/abisheek/Documents/my_python_projects/kolamSIH/ChatGPT Image Sep 21, 2025, 01_00_54 PM.png'
    # =====================================================================
    
    try:
        # Analyze the image
        print("Analyzing kolam image with machine learning...")
        analysis = analyzer.analyze_image(image_path)
        
        # Print results
        print("\n=== MACHINE LEARNING KOLAM ANALYSIS RESULTS ===")
        print(f"Regional Style: {analysis['regional_style'].name}")
        print(f"Confidence: {analysis['confidence']:.2f}")
        print(f"Symmetry Type: {analysis['symmetry_type']}")
        print(f"Design Complexity: {analysis['design_complexity']}")
        print(f"Processing Time: {analysis['processing_time']:.2f} seconds")
        
        if 'error' in analysis:
            print(f"Error: {analysis['error']}")
        
        # For a real application, you would need to train on actual kolam images
        print("\nNote: This is a demonstration with a simple model.")
        print("For accurate results, train on a dataset of real kolam images.")
            
    except Exception as e:
        print(f"Error analyzing image: {e}")
        print("Please check the image path.")

if __name__ == "__main__":
    main()