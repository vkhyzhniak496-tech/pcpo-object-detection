# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 20:57:13 2026

@author: stasn
"""
import cv2
import numpy as np
import cv2

from src.preprocessing import preprocess_frame


vid = cv2.VideoCapture("data/templates/s8.mp4")

if not vid.isOpened():
    raise FileNotFoundError("nie ma filmu")

ret, frame = vid.read()

if ret:
    edges, angles = preprocess_frame(frame)

    hsv_vis = np.zeros(
    (angles.shape[0], angles.shape[1], 3),
    dtype=np.uint8
    )
    
    angle_mask = edges > 0
    
    hue = (
        (angles + np.pi) * 180 / (2 * np.pi)
    ).astype(np.uint8) % 180
    
    hsv_vis[:, :, 0] = hue
    hsv_vis[:, :, 1] = 255
    hsv_vis[:, :, 2] = edges
    
    gradient_color = cv2.cvtColor(
        hsv_vis,
        cv2.COLOR_HSV2BGR
    )


    angle_visual = np.zeros_like(angles, dtype=np.uint8)
    
    angle_mask = edges > 0
    
    angle_visual[angle_mask] = (
        (angles[angle_mask] + np.pi)
        * 255 / (2 * np.pi)
    ).astype(np.uint8)
    
    cv2.imshow("Gradient angles", angle_visual)
    cv2.imshow("Gradient directions", gradient_color)
    cv2.waitKey(0)

vid.release()
cv2.destroyAllWindows()