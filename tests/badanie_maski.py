import cv2
import numpy as np

vid = cv2.VideoCapture(r'data\templates\s8.mp4')
ok, frame = vid.read()

if not ok:
    raise RuntimeError("Nie udało się odczytać klatki z filmu")

clicked_points = []


def redraw_outline():
    image = frame.copy()

    for point in clicked_points:
        cv2.circle(image, point, 4, (0, 0, 255), -1)

    if len(clicked_points) >= 2:
        cv2.polylines(
            image,
            [np.array(clicked_points, dtype=np.int32)],
            isClosed=True,
            color=(0, 255, 0),
            thickness=2,
        )

    cv2.imshow(window_name, image)


def get_pixel_coordinates(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        clicked_points.append((x, y))
        print(f"{(x, y)}")
        redraw_outline()

    elif event == cv2.EVENT_RBUTTONDOWN and clicked_points:
        removed = clicked_points.pop()
        print(f"Usunięto: {removed}")
        redraw_outline()


window_name = "frame"
cv2.namedWindow(window_name)
cv2.setMouseCallback(window_name, get_pixel_coordinates)
redraw_outline()

print("Lewy klik: dodaj punkt | Prawy klik: usuń ostatni punkt | R: usuń wszystko | Q: zakończ")

while True:
    key = cv2.waitKey(1) & 0xFF

    if key == ord("r"):
        clicked_points.clear()
        redraw_outline()
    elif key == ord("q"):
        break

print("Koordynaty:", clicked_points)
vid.release()
cv2.destroyAllWindows()