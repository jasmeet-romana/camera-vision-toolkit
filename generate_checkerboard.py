
import cv2
import numpy as np

# Checkerboard dimensions
rows = 7
cols = 10
square_size = 60

# Create an empty grayscale image
image = np.zeros(
    (rows * square_size, cols * square_size),
    dtype=np.uint8
)

# Generate the checkerboard pattern
for row in range(rows):
    for col in range(cols):
        if (row + col) % 2 == 0:
            image[
                row * square_size:(row + 1) * square_size,
                col * square_size:(col + 1) * square_size
            ] = 255

# Save the checkerboard image
cv2.imwrite("images/checkerboard.png", image)

# Display the image
cv2.imshow("Checkerboard", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
