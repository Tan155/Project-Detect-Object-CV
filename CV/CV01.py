import cv2

cap = cv2.VideoCapture(0) # Connect Camera , 0 คือ กล้องตัวแรกของเครื่องเรา

print('q is exit')

while True:
    success, img = cap.read() # อ่านผ่านตจากกล้องทีละ Frame

    if not success:
        break

    #สร้างภาพวงกลม(image, (x, y), radius, (B, G, R), thickness)
    cv2.circle(img, (320, 240), 50, (0,255,0), 2) 
    cv2.putText(img, "Hello Thanthap", (50,50), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow("Webcam", img) #แสดงหน้าต่างใน Webcam
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()