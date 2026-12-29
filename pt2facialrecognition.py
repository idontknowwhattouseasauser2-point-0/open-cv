import cv2, numpy, os
basedata="database (super secret)"
images=[]
labels=[]
names={}
id=0
camera=cv2.VideoCapture(0)
facecascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
for subdirectories,directories,files in os.walk(basedata):
    for directory in directories:
        names[id]=directory
        path=os.path.join(basedata,directory)
        for file in os.listdir(path):
            imgpath=os.path.join(path,file)
            image=cv2.imread(imgpath,cv2.IMREAD_GRAYSCALE)
            images.append(image)
            labels.append(id)
        id=id+1

(images,labels)=[numpy.array(lis) for lis in [images,labels]]
model=cv2.face.LBPHFaceRecognizer_create()
model.train(images,labels)
print("model ready")

while True:
    returnValue, pic=camera.read()
    if returnValue==False:
        continue

    facegrey=cv2.cvtColor(pic,cv2.COLOR_BGR2GRAY)
    faces=facecascade.detectMultiScale(facegrey,1.3,4)
    for face in faces:
      x,y,w,h=face
      cv2.rectangle(pic,(x,y),(x+w,y+h),(0, 255, 255))
      meface=facegrey[y:y+h,x:x+w]
      meface=cv2.resize(meface,(130,100))
      prediction=model.predict(meface)
      print(prediction)
      cv2.putText(pic,names[prediction[0]],(300,20),cv2.FONT_HERSHEY_PLAIN,1,(0,255,255))
      print(names)

    cv2.imshow("piccy",pic)
    Key=cv2.waitKey(10)
    if Key==27:
      break


