# import cv2
# import numpy as np

# width, height = 250, 350

# img = cv2.imread("resources/docs.png")

# plts1 = np.float32([[1325,280],[706,292],[241,769],[676,784]])  
# plts2 = np.float32([[0,0],[width,0],[0,height],[width,height]])  

# matrix = cv2.getPerspectiveTransform(plts1, plts2)

# img_out = cv2.warpPerspective(img, matrix, (width, height))

# cv2.imshow("Original Image", img)
# cv2.imshow("Warped Image", img_out)  

# cv2.waitKey(0)

import cv2
import numpy as np

# Create a wrapped perspective of an image
width, height = 900, 900

img = cv2.imread("resources/docs.jpg")

ptls1 = np.float32([[316,287],[715,291],[230,802],[718,796]])  
ptls2 = np.float32([[0,0],[width,0],[width,height],[0,height]])

matrix = cv2.getPerspectiveTransform(ptls1, ptls2)
img_output = cv2.warpPerspective(img, matrix, (width, height))

cv2.imshow("Original Image", img)
cv2.imshow("Wrapped Perspective", img_output)
cv2.waitKey(0)
