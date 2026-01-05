import cv2

from ultralytics import YOLO

model = YOLO('best.pt')

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    if not success: break
    
    img = cv2.flip(img, 1)
    img = cv2.resize(img, (1000, 700))
    result = model(img, stream=True, conf=0.3)

    for r in result:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            name = model.names[cls]

            color = (0,255,0)
            cv2.rectangle(img, (x1,y1), (x2,y2), color, 2)

            label = f"{name} {conf:.2f}"
            t_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_COMPLEX, 0.6, 2)[0]
            cv2.rectangle(img, (x1,y1), (x1 + t_size[0], y1 - t_size[1] - 5), color, -1)
            cv2.putText(img, label, (x1, y1 - 5), cv2.FONT_HERSHEY_COMPLEX, 0.6, (255,255,255), 2)

    
    cv2.imshow("Detection Object", img)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()