import cv2
import numpy as np

img = cv2.imread("resources/lena.png")

img_hor = np.hstack((img, img))  # Horizontal stack
img_ver = np.vstack((img, img))  # Vertical stack

cv2.imshow("Horizontal Stack", img_hor)
cv2.imshow("Vertical Stack", img_ver)

cv2.waitKey(0)