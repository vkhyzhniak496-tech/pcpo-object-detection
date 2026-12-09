# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 11:19:18 2026

@author: stasn
"""


import cv2
import numpy as np

from src.preprocessing import preprocess_frame


def main():

    vid = cv2.VideoCapture("data/templates/s8.mp4")

    if not vid.isOpened():
        raise FileNotFoundError("brak filmu")

    frame_number = 0

    while True:

        ret, frame = vid.read()

        if not ret:
            break

        frame_number += 1

        edges, angles = preprocess_frame(frame)

        angle_visual = np.zeros_like(angles, dtype=np.uint8)

        mask = edges > 0

        angle_visual[mask] = (
            (angles[mask] + np.pi) * 255 / (2 * np.pi)
        ).astype(np.uint8)

        cv2.imshow("Canny wszystkie klatki", edges)
        cv2.imshow("Gradient angles", angle_visual)

        print(f"klatka: {frame_number}")

        if cv2.waitKey(1) & 0xFF == 27:
            break

    vid.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
