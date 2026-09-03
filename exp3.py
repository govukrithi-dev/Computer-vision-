import cv2

# Full path to your image (change extension if needed)
image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\inputpic.jpg"

# Read image
image = cv2.imread(image_path)

if image is None:
    print("Error: Could not read the image. Check file name and extension.")
else:
    print("Image loaded successfully!")

    # Show original image
    cv2.imshow("Original Image", image)

    # Convert to grayscale (Canny works better on gray image)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply Canny Edge Detection
    edges = cv2.Canny(gray, 100, 200)

    # Show edges (outline)
    cv2.imshow("Canny Edge Detection (Outline)", edges)

    # Save output
    cv2.imwrite("canny_output.jpg", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
