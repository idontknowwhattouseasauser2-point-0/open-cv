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

i=1
while i<=20:
    returnValue, pic=camera.read()
    if returnValue==False:
       continue#passive aggresive much?

    facegray=cv2.cvtColor(pic,cv2.COLOR_BGR2GRAY)
    faces=facecascade.detectMultiScale(facegray,1.3,4)
    
    for face in faces:
        print("testing 1 2 3 1 2 3")
        x,y,w,h=face
        cv2.rectangle(pic,(x,y),(x+w,y+h),(0, 255, 255))
        meface=facegray[y:y+h,x:x+w]
        meface=cv2.resize(meface,(130,100))
        cv2.imwrite("%s/%s.png"%(path,i),meface)
        
    cv2.imshow("image",pic)
    Key=cv2.waitKey(10)
    if Key==27:
        break
    i=i+1