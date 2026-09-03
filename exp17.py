import cv2

# Read image
img = cv2.imread("C:/Users/MAITHREYEE/OneDrive/Desktop/computer vision/image/inputpic.jpg")

# Check if image loaded
if img is None:
    print("Image not found")
else:
    # Add watermark text
    cv2.putText(img, "Watermark", (50,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (255,255,255), 2)

    # Show image
    cv2.imshow("Watermarked Image", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
