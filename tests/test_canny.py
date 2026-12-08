import cv2
import numpy as np


def main():
    vid = cv2.VideoCapture(r'data\templates\s8.mp4')
    if not vid.isOpened():
        raise FileNotFoundError("Nie można otworzyć pliku data\\templates\\s8.mp4")

    cv2.namedWindow('Podglad Pre-processingu', cv2.WINDOW_NORMAL)

    # Tryb startowy ('1' - surowy BGR kolegi, '2'-'6' - inne przestrzenie barw i filtry)
    mode = ord('4')
    paused = False
    last_frame = None

    modes_desc = {
        ord('1'): "1: Surowy BGR + Canny (50/150) ",
        ord('2'): "2: GRAY + Gauss(3x3) + Canny (50/150)",
        ord('3'): "3: HSV-V (Value) + Gauss(5x5) + Canny (50/150)",
        ord('4'): "4: Lab-L (Luminance) + Gauss(7x7) + Canny (50/150)",
        ord('5'): "5: Lab-L + Bilateral(d=7) + Canny (50/150)",
        ord('6'): "6: YCrCb-Y + Gauss(5x5) + Canny (50/150)",
    }

    while True:
        if not paused:
            ret, frame = vid.read()
            if not ret:
                # Zapętlenie wideo, żeby wygodnie oglądać bez restartu skryptu
                vid.set(cv2.CAP_PROP_POS_FRAMES, 0)
                continue
            last_frame = frame

        if last_frame is not None:
            if mode == ord('1'):
                edges = cv2.Canny(last_frame, 50, 150, apertureSize=3, L2gradient=True)
            elif mode == ord('2'):
                ch = cv2.cvtColor(last_frame, cv2.COLOR_BGR2GRAY)
                edges = cv2.Canny(cv2.GaussianBlur(ch, (3, 3), 0.8), 50, 150, L2gradient=True)
            elif mode == ord('3'):
                ch = cv2.cvtColor(last_frame, cv2.COLOR_BGR2HSV)[:, :, 2]
                edges = cv2.Canny(cv2.GaussianBlur(ch, (5, 5), 1.2), 50, 150, L2gradient=True)
            elif mode == ord('4'):
                ch = cv2.cvtColor(last_frame, cv2.COLOR_BGR2LAB)[:, :, 0]
                edges = cv2.Canny(cv2.GaussianBlur(ch, (7, 7), 1.7), 50, 150, L2gradient=True)
            elif mode == ord('5'):
                ch = cv2.cvtColor(last_frame, cv2.COLOR_BGR2LAB)[:, :, 0]
                edges = cv2.Canny(cv2.bilateralFilter(ch, 7, 50, 50), 50, 150, L2gradient=True)
            elif mode == ord('6'):
                ch = cv2.cvtColor(last_frame, cv2.COLOR_BGR2YCrCb)[:, :, 0]
                edges = cv2.Canny(cv2.GaussianBlur(ch, (5, 5), 1.2), 50, 150, L2gradient=True)

            # Konwersja na BGR tylko po to, by dopisać czytelny opis trybu w rogu ekranu
            vis = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
            cv2.putText(
                vis,
                modes_desc.get(mode, ""),
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2,
            )
            cv2.imshow('Podglad Pre-processingu', vis)

        key = cv2.waitKey(25) & 0xFF
        if key == 27:  # ESC - wyjście
            break
        elif key == ord(' '):  # Spacja - pauza / wznowienie
            paused = not paused
        elif key in modes_desc:
            mode = key

    vid.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()