import cv2

image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\input.jpg"

image = cv2.imread(image_path)

if image is None:
    print("Error: Could not read the image.")
else:
    print("Image loaded successfully!")
    cv2.imshow("Original Image", image)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Grayscale Image", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
