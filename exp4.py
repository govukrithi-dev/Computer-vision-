import cv2
import matplotlib.pyplot as plt

# Full path to your image (change extension if needed)
image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\inputpic.jpg"

# Read image
image = cv2.imread(image_path)

if image is None:
    print("Error: Could not read the image. Check file name and extension.")
else:
    print("Image loaded successfully!")

    # Convert to grayscale (Histogram Equalization works on gray images)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply Histogram Equalization
    equalized = cv2.equalizeHist(gray)

    # Show images using OpenCV
    cv2.imshow("Original Grayscale Image", gray)
    cv2.imshow("Histogram Equalized Image", equalized)

    # Save output image
    cv2.imwrite("equalized_output.jpg", equalized)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
