import cv2

image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\input.jpg"

img = cv2.imread(image_path)

if img is None:
    print("Error: Image not found")
else:
    rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    cv2.imshow("Original Image", img)
    cv2.imshow("270 Degree Rotation", rotated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
