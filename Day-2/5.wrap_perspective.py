import cv2
import numpy as np

# Create a wrapped perspective of an image
width, height = 250, 350

img = cv2.imread("resources/cards.jpg")

ptls1 = np.float32([[217,240],[600,108],[1106,253],[497,725]])
ptls2 = np.float32([[0,0],[width,0],[width,height],[0,height]])

matrix = cv2.getPerspectiveTransform(ptls1, ptls2)
img_output = cv2.warpPerspective(img, matrix, (width, height))

cv2.imshow("Original Image", img)
cv2.imshow("Wrapped Perspective", img_output)
cv2.waitKey(0)