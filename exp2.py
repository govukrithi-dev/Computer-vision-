import cv2

# Correct full path to your image
image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\input.jpg"

image = cv2.imread(image_path)

if image is None:
    print("Error: Could not read the image. Check file name and extension.")
else:
    print("Image loaded successfully!")

    cv2.imshow("Original Image", image)

    # Apply Gaussian Blur
    blurred = cv2.GaussianBlur(image, (5, 5), 0)

    cv2.imshow("Gaussian Blurred Image", blurred)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
