import cv2

image1 = cv2.imread("Cole_Palmer.jpg",cv2.IMREAD_COLOR)
cv2.imshow("original image of cole palmer",image1)
cv2.waitKey(0)

(rows,columns) = image1.shape[:2]
r = cv2.getRotationMatrix2D((columns/2,rows/2),45,1)
results = cv2.warpAffine(image1,r,(columns,rows))
cv2.imshow("rotatedimageby45",results)
cv2.waitKey(0)
r1 = cv2.getRotationMatrix2D((columns/2,rows/2),90,1)
results1 = cv2.warpAffine(image1,r1,(columns,rows))
cv2.imshow("rotatedimageby90",results1)
cv2.waitKey(0)
r2 = cv2.getRotationMatrix2D((columns/2,rows/2),180,1)
results2 = cv2.warpAffine(image1,r2,(columns,rows))
cv2.imshow("rotatedimageby180",results2)
cv2.waitKey(0)
r3 = cv2.getRotationMatrix2D((columns/2,rows/2),270,1)
results3 = cv2.warpAffine(image1,r3,(columns,rows))
cv2.imshow("rotatedimageby270",results3)
cv2.waitKey(0)

cv2.destroyAllWindows()

