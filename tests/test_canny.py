import cv2 as cv2
import numpy as np


def main():
    vid = cv2.VideoCapture(r'data\templates\s8.mp4')
    frame_N = 0

    cv2.namedWindow('Canny', cv2.WINDOW_NORMAL)
    
    while True:
        ret, frame = vid.read()
        if not ret:
            break
        frame_N += 1
        if frame_N % 10 == 0:
            frame = cv2.Canny(frame, 50, 150, apertureSize=3, L2gradient=True)
            cv2.imshow('Canny', frame)
            if cv2.waitKey(1) & 0xFF == 27:  # ESC key to exit
                break

    vid.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()