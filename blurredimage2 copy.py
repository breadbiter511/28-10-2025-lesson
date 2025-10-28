import cv2
import numpy as np

image1 = cv2.imread("sloth.jpg",cv2.IMREAD_COLOR)
cv2.imshow("original image of nintendo",image1)
cv2.waitKey(0)

greyimage = cv2.cvtColor(image1,cv2.COLOR_BGR2GRAY)
cv2.imshow("greyimage",greyimage)
cv2.waitKey(0)

cv2.destroyAllWindows()