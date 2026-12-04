
import cv2

# Load the checkerboard image
image = cv2.imread("images/checkerboard.png")

# Check if the image was loaded successfully
if image is None:
    print("Error: Could not load image.")
    exit(1)

# Convert the image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Define the number of internal corners
pattern_size = (9, 6)

# Detect checkerboard corners
found, corners = cv2.findChessboardCorners(
    gray, pattern_size
)

# Check the detection result
if found:
    print("Checkerboard detected successfully!")
    print("Number of corners:", len(corners))

    # Draw detected corners
    cv2.drawChessboardCorners(
        image, pattern_size, corners, found
    )

    # Save the processed image
    cv2.imwrite("output/detected_corners.png", image)

else:
    print("Checkerboard not detected.")

# Display the result
cv2.imshow("Checkerboard Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
