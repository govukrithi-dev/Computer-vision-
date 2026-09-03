import cv2

# Video path
video_path = r"C:\Users\MAITHREYEE\OneDrive\Desktop\mixkit-girl-putting-together-a-figure-with-legos-42182-hd-ready.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Cannot open video!")
    exit()

print("Press:")
print("N - Normal")
print("S - Slow")
print("F - Fast")
print("Q - Quit")

speed = 30  # Normal speed

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        print("Video Finished")
        break

    cv2.imshow("Video Player", frame)

    key = cv2.waitKey(speed) & 0xFF

    if key == ord('s'):
        speed = 100      # Slow
        print("Slow Motion")

    elif key == ord('n'):
        speed = 30       # Normal
        print("Normal Speed")

    elif key == ord('f'):
        speed = 1        # Fast
        print("Fast Motion")

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
