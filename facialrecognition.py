import cv2, os, time

database="database (super secret)"
subdata="Sadaf"
path=os.path.join(database, subdata)
print(path)
if not os.path.isdir(path):
    os.mkdir(path)

camera=cv2.VideoCapture(0)
time.sleep(1)
facecascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
for i in range(5):
    returnValue, pic=camera.read()
    facegray=cv2.cvtColor(pic,cv2.COLOR_BGR2GRAY)
    faces=facecascade.detectMultiScale(facegray,1.3,4)
    for face in faces:
        x,y,w,h=face
        cv2.rectangle(pic,(x,y),(x+w,y+h),(0, 255, 255))
    #if returnValue==False:
       # continue#passive aggresive much?
    cv2.imwrite("%s/%s.png"%(path,i+1),pic)
    cv2.imshow("image",pic)
    

    cv2.waitKey(0)