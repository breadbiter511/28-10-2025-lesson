import cv2

image1 = cv2.imread("House.jpg",cv2.IMREAD_COLOR)
cv2.imshow("original image of house",image1)
cv2.waitKey(0)

image2 = cv2.imread("Augustine_volcano.jpg",cv2.IMREAD_COLOR)
cv2.imshow("original image of house",image2)
cv2.waitKey(0)



edges = cv2.Canny(image1,100,200)
cv2.imshow("edgedetect",edges)
cv2.waitKey(0)

edges2 = cv2.Canny(image2,100,200)
cv2.imshow("edgedetect",edges2)
cv2.waitKey(0)

edges3 = cv2.Canny(image3,100,200)
cv2.imshow("edgedetect",edges3)
cv2.waitKey(0)