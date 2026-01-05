import cv2
from ultralytics import YOLO
import time

model = YOLO('yolov8n.pt')

cap = cv2.VideoCapture(0)
ptime = 0
while True:
    screen, img = cap.read()
    img = cv2.flip(img, 1)
    if not screen: break

    results = model(img, stream=True)
    
    for r in results:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            cv2.rectangle(img, (x1,y1), (x2,y2), (255,0,255), 3)

            cls = int(box.cls[0])
            name = model.names[cls]
            cv2.putText(img, name, (x1, y1 -  10), cv2.FONT_HERSHEY_COMPLEX, 1, (255,0,0), 2)


    ctime = time.time()
    fps = 1 / (ctime - ptime)
    ptime = ctime
    cv2.putText(img, f'FPS:{int(fps)}', (20,50), cv2.FONT_HERSHEY_COMPLEX, 0.75,  (255,0,255), 1)

    cv2.imshow("YOLO", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()