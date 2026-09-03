import cv2

image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\inputpic.jpg"

img = cv2.imread(image_path)

# Smaller
small = cv2.resize(img, None, fx=0.5, fy=0.5)

# Bigger
big = cv2.resize(img, None, fx=2, fy=2)

cv2.imshow("Original", img)
cv2.imshow("Smaller Image", small)
cv2.imshow("Bigger Image", big)

cv2.waitKey(0)
cv2.destroyAllWindows()
