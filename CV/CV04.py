import cv2

from ultralytics import YOLO

model = YOLO('best.pt')

cap = cv2.VideoCapture(0)

while True:
    screen, img = cap.read()
    
    if not screen: break

    img = cv2.flip(img, 1)
    img = cv2.resize(img, (1000, 700))
    result = model(img, stream=True)

    for r in result:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

            cv2.rectangle(img, (x1,y1), (x2,y2), (0,255,0), 1)
            cls = int(box.cls[0])
            name = model.names[cls]
            cv2.putText(img, name, (x1, y1 - 10), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0,255,0), 2)

    cv2.imshow("Object Detection", img)

    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()