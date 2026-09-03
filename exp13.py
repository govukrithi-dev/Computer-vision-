import cv2
import numpy as np

image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\inputpic.jpg"

img = cv2.imread(image_path)

if img is None:
    print("Error: Image not found")
else:
    rows, cols, ch = img.shape

    pts1 = np.float32([[50,50], [200,50], [50,200]])
    pts2 = np.float32([[10,100], [200,50], [100,250]])

    matrix = cv2.getAffineTransform(pts1, pts2)
    affine = cv2.warpAffine(img, matrix, (cols, rows))

    cv2.imshow("Original Image", img)
    cv2.imshow("Affine Transformation", affine)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
