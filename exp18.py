import cv2

img = cv2.imread(r"C:\Users\MAITHREYEE\OneDrive\Desktop\computer vision\image\input.jpg")

roi = img[100:300,100:300]

img[350:550,350:550] = roi

cv2.imshow("ROI Image",img)

cv2.waitKey(0)
cv2.destroyAllWindows()
