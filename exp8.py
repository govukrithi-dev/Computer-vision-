import cv2
import numpy as np

image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\input.jpg"

img = cv2.imread(image_path)
kernel = np.ones((5,5), np.uint8)

dilated = cv2.dilate(img, kernel, iterations=1)

cv2.imshow("Original", img)
cv2.imshow("Dilated Image", dilated)
cv2.waitKey(0)
cv2.destroyAllWindows()
