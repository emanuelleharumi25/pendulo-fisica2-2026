import cv2
import numpy as np
import pandas as pd

video = cv2.VideoCapture("pendulo.mp4")

fps = video.get(cv2.CAP_PROP_FPS)

dados = []

frame_num = 0

while True:
    ret, frame = video.read()

    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower = np.array([20,40,40])
    upper = np.array([90,255,255])

    mask = cv2.inRange(hsv, lower, upper)

    contornos, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if contornos:

        maior = max(contornos, key=cv2.contourArea)

        area = cv2.contourArea(maior)

        if area > 50:

            M = cv2.moments(maior)

            if M["m00"] != 0:

                x = M["m10"]/M["m00"]
                y = M["m01"]/M["m00"]

                tempo = frame_num/fps

                dados.append(
                    [frame_num, tempo, x, y]
                )

    frame_num += 1

video.release()

df = pd.DataFrame(
    dados,
    columns=[
        "frame",
        "tempo_s",
        "x",
        "y"
    ]
)

df.to_csv(
    "dados_pendulo.csv",
    index=False
)

print(df.head())

print()
print("Total de pontos:", len(df))
print("Arquivo salvo: dados_pendulo.csv")
