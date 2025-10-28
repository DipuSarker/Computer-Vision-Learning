import cv2

### Resize Image ###
# img = cv2.imread("resources/lambo.png")
# print(img.shape)

# img_resized = cv2.resize(img, (300,200))
# print(img_resized.shape)

# cv2.imshow("Original Image", img)
# cv2.imshow("Resized Image", img_resized)

# cv2.waitKey(0)

### Crop Image ###

img = cv2.imread("resources/lambo.png")

crop_img = img[0:200, 200:500]  # [y1:y2, x1:x2]

cv2.imshow("Original Image", img)
cv2.imshow("Cropped Image", crop_img)
cv2.waitKey(0)