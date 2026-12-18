import cv2, os, time

database="database (super secret)"
subdata="Sadaf"
path=os.path.join(database, subdata)
print(path)
if not os.path.isdir(path):
    os.mkdir(path)

camera=cv2.VideoCapture(0)
time.sleep(1)
for i in range(5):
    returnValue, pic=camera.read()
    #if returnValue==False:
       # continue#passive aggresive much?
    cv2.imwrite("%s/%s.png"%(path,i+1),pic)
    cv2.imshow("image",pic)

    cv2.waitKey(0)