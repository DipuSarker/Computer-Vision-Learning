import cv2

# Load an image from file

# img = cv2.imread("resources/lena.png")
# cv2.imshow("output", img)
# cv2.waitKey(0)
# print(img.shape)

# Load a video from file
# cap = cv2.VideoCapture("resources/elon.mp4")

# while True:
#     success, img = cap.read()
#     if not success:
#         break
#     cv2.imshow("output", img)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# Load a video from webcam
cap = cv2.VideoCapture(0)

cap.set(3, 640)  # Set width
cap.set(4, 480)  # Set height

while True:
    success, img = cap.read()
    if not success:
        break
    cv2.imshow("output", img)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break