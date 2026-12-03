import cv2
import numpy as np
import turtle

# Step 1: Analyze the kolam image
def analyze_kolam(image_path):
    # Read image
    img = cv2.imread(image_path)
    if img is None:
        print("Image not found!")
        return None
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Threshold to get dots
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)
    
    # Find contours (dots)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Extract dot positions
    dots = []
    for cnt in contours:
        (x, y), radius = cv2.minEnclosingCircle(cnt)
        dots.append((int(x), int(y)))
    
    return dots

# Step 2: Recreate using turtle
def draw_kolam(dots):
    # Setup turtle
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Kolam Recreation")
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    
    # Normalize coordinates
    if not dots:
        print("No dots to draw!")
        return
    
    # Scale and shift to turtle coordinates
    xs = [x for x, y in dots]
    ys = [y for x, y in dots]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    
    scaled_dots = [((x - min_x) - (max_x - min_x)/2, (y - min_y) - (max_y - min_y)/2) for x, y in dots]
    
    # Draw dots
    for x, y in scaled_dots:
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.dot(6, "black")
    
    turtle.done()

# Step 3: Get user input
if __name__ == "__main__":
    path = '/Users/abisheek/Documents/my_python_projects/kolamSIH/sampleimg.jpg'
    dots = analyze_kolam(path)
    draw_kolam(dots)
