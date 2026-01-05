import cv2

cap = cv2.VideoCapture(0)

while True:
    screen, img = cap.read()

    if not screen:
        break

    cv2.rectangle(img, (200, 110) ,(400, 300), (0, 255, 0), 1)
    cv2.putText(img, "Hello Thanthap", (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (255,0,0), 1)

    cv2.imshow("Webcam", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()