import cv2, numpy

alotofframes=cv2.VideoCapture("video.mp4")
for i in range(60):
    returnValue, background=alotofframes.read()
    if returnValue==False:
        continue

while(alotofframes.isOpened()):
    returnValue, scarlet=alotofframes.read()
    if returnValue==False:
        continue
    derder=cv2.cvtColor(scarlet,cv2.COLOR_BGR2HSV)
    lowerred=numpy.array([100,40,40])
    upperred=numpy.array([100,255,255])
    maskone=cv2.inRange(derder,lowerred,upperred)
    lowerred=numpy.array([155,40,40])
    upperred=numpy.array([180,255,255])
    masktwo=cv2.inRange(derder,lowerred,upperred)
    maskone=maskone+masktwo

    maskone=cv2.morphologyEx(maskone,cv2.MORPH_OPEN,numpy.ones((3,3),numpy.uint8),iterations=3)
    maskone=cv2.dilate(maskone,numpy.ones((3,3),numpy.uint8),iterations=1)

    masktwo=cv2.bitwise_not(maskone)
    result1=cv2.bitwise_and(background,background,mask=maskone)
    result2=cv2.bitwise_and(scarlet,scarlet,mask=masktwo)
    frame=cv2.addWeighted(result1,1,result2,1,1)
    cv2.imshow("dissapear!!!!!!!!!!!!!!!!!!!!!!!!", frame)
    key=cv2.waitKey(10)

    if key==27:
        break