import cv2
import numpy as np

video = cv2.VideoCapture("pendulo.mp4")

while True:
    ret, frame = video.read()

    if not ret:
        break

    #converte para HSV, melhor para detectar cor
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    #faixa de cor para amarelo/verde do limão
    lower = np.array([20, 40, 40])
    upper = np.array([90, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)

    contornos, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if contornos:
        maior = max(contornos, key=cv2.contourArea)
        area = cv2.contourArea(maior)

        if area > 50:
            M = cv2.moments(maior)

            if M["m00"] != 0:
                x = int(M["m10"] / M["m00"])
                y = int(M["m01"] / M["m00"])

                cv2.circle(frame, (x, y), 8, (0, 0, 255), -1)
                cv2.putText(frame, f"x={x}, y={y}", (x+10, y),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    cv2.imshow("Deteccao do limao", frame)
    cv2.imshow("Mascara", mask)

    if cv2.waitKey(20) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()
