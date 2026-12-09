import cv2
import numpy as np

def preprocess_frame(frame):
    pass
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)    
    value = hsv[:, :, 2]
    blurred = cv2.GaussianBlur(value, (7, 7), 1.7)
    edges = cv2.Canny(blurred, 50, 150, apertureSize=3, L2gradient=True)
    gx = cv2.Sobel(blurred, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(blurred, cv2.CV_32F, 0, 1, ksize=3)
    angles = np.arctan2(gy, gx)
    return edges, angles