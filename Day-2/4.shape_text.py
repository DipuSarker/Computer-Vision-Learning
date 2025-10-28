import cv2
import numpy as np

img = np.zeros((512, 512, 3))
print(img.shape)

img[:] = 0, 0, 255   #BGR

# create a line
# img = cv2.line(img, (0,0), (200,180), (255,0,0), 3)

# create a rectangle
# img = cv2.rectangle(img, (0,0), (250, 350), (0,255,0), 5)

# create a circle
# img = cv2.circle(img, (300,150), 50, (255, 0, 0), 5)


# Put text on image
cv2.putText(img, "Flora systems", (150, 250), cv2.FONT_HERSHEY_COMPLEX, 1 ,(0,255,0), 2)



cv2.imshow("Image", img)
cv2.waitKey(0)

