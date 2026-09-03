import cv2
import numpy as np

image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\inputpic.jpg"

img = cv2.imread(image_path)

if img is None:
    print("Error: Image not found")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = np.float32(gray)

    dst = cv2.cornerHarris(gray, 2, 3, 0.04)
    dst = cv2.dilate(dst, None)

    img[dst > 0.01 * dst.max()] = [0, 0, 255]

    cv2.imshow("Harris Corner Detection", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
