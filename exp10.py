import cv2

image_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\inputpic.jpg"

img = cv2.imread(image_path)

rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

cv2.imshow("90 Degree Rotation", rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()
