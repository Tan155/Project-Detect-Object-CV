import cv2
import time

cap = cv2.VideoCapture(0)
pTime = 0 # เวลาใน frame ก่อนหน้า

while True:
    screen, img = cap.read()

    if not screen:
        break

    img = cv2.flip(img, 1) # 1 คือ กลับด้านแนวนอน

    img = cv2.resize(img, (680, 420))  # ปรับขนาดภาพ
    
    # CALCULATE FPS
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime

    cv2.rectangle(img, (200,110), (400,300), (0,255,0), 1 )
    cv2.putText(img, f'FPS: {int(fps)}', (20,70), cv2.FONT_HERSHEY_COMPLEX, 3, (255,0,255), 3)

    cv2.imshow("Webcam", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()