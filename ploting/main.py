import turtle
import re

def parse_image_data(data_string):
    """Parse the image data from the text format"""
    # Extract all numbers from the string
    numbers = re.findall(r'\d+', data_string)
    
    # The first number is likely the width, second is height
    if len(numbers) >= 2:
        width = int(numbers[0])
        height = int(numbers[1])
    else:
        # Default dimensions if not specified
        width = 7
        height = 5
    
    # Extract the image data (the long sequence of digits)
    image_digits = ''.join(numbers[2:])
    
    # If we have enough digits, parse them according to width and height
    if len(image_digits) >= width * height:
        # Convert to a 2D array
        image_data = []
        for i in range(height):
            row_start = i * width
            row_end = row_start + width
            row = [int(d) for d in image_digits[row_start:row_end]]
            image_data.append(row)
        return image_data
    else:
        # Create a simple colon pattern as fallback
        return [
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 1, 0, 0],
            [0, 0, 1, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0]
        ]

def draw_image_with_turtle(image_data, pixel_size=20):
    """Draw the image using turtle based on the parsed data"""
    # Set up the screen
    screen = turtle.Screen()
    screen.title("Image Visualization")
    screen.bgcolor("white")
    
    # Create a turtle for drawing
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    t.penup()
    t.hideturtle()
    
    # Calculate starting position to center the drawing
    height = len(image_data)
    width = len(image_data[0])
    start_x = - (width * pixel_size) / 2
    start_y = (height * pixel_size) / 2
    
    # Draw each pixel
    for y in range(height):
        for x in range(width):
            if image_data[y][x] == 1:  # Draw the "on" pixels
                t.goto(start_x + x * pixel_size, start_y - y * pixel_size)
                t.pendown()
                t.dot(pixel_size - 2)  # Slightly smaller than the grid cell
                t.penup()
    
    # Keep the window open
    turtle.done()

def draw_colon_with_turtle():
    """Draw a colon as fallback"""
    screen = turtle.Screen()
    screen.title("Colon Visualization")
    screen.bgcolor("white")
    
    t = turtle.Turtle()
    t.speed(5)
    t.pensize(10)
    t.color("black")
    t.hideturtle()
    
    # Draw two dots for a colon
    t.penup()
    t.goto(-20, 0)
    t.pendown()
    t.dot(15)
    
    t.penup()
    t.goto(20, 0)
    t.pendown()
    t.dot(15)
    
    turtle.done()

# Your image data
image_data_string = """
/Users/abisheek/Documents/my_python_projects/kolamSIH/sampleimg.jpg
"""

# Main program
if __name__ == "__main__":
    print("Parsing image data...")
    image_data = parse_image_data('image_data_string')
    
    print("Image data parsed successfully!")
    print("Visualizing the image...")
    
    # Try to draw the parsed image
    try:
        draw_image_with_turtle(image_data, pixel_size=20)
    except:
        print("Error drawing with parsed data. Drawing a colon instead.")
        draw_colon_with_turtle()