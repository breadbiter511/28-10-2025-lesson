import cv2
import numpy as np
#numpy is numerical python

image1 = cv2.imread("sloth.jpg",cv2.IMREAD_COLOR)
cv2.imshow("SLOTH",image1)
cv2.waitKey(0)

reflectiveborderimage = cv2.copyMakeBorder(image1,60,60,40,40,cv2.BORDER_REFLECT,value=1)
cv2.imshow("SLOTH2",reflectiveborderimage)
cv2.waitKey(0)  