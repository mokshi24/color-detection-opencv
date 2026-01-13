import cv2
import os
import numpy as np

# -----------------------------
# Dataset path (current folder)
# -----------------------------
DATASET_PATH = "."

# -----------------------------
# Build color reference
# -----------------------------
color_ref = {}

for folder_name in os.listdir(DATASET_PATH):
    folder_path = os.path.join(DATASET_PATH, folder_name)

    if not os.path.isdir(folder_path) or folder_name.startswith('.'):
        continue

    colors = []

    for img_file in os.listdir(folder_path):
        img = cv2.imread(os.path.join(folder_path, img_file))
        if img is None:
            continue

        img = cv2.resize(img, (100, 100))
        colors.append(img.mean(axis=(0, 1)))  # BGR average

    if colors:
        color_ref[folder_name] = np.mean(colors, axis=0)

# -----------------------------
# Detect closest color
# -----------------------------
def detect_color(b, g, r):
    min_dist = float('inf')
    detected_color = ""

    for name, (cb, cg, cr) in color_ref.items():
        dist = abs(b - cb) + abs(g - cg) + abs(r - cr)
        if dist < min_dist:
            min_dist = dist
            detected_color = name

    return detected_color

# -----------------------------
# Load test image
# -----------------------------
img = cv2.imread("testimage.png")
if img is None:
    print("Error: testimage.png not found")
    exit()

img = cv2.resize(img, (800, 600))

# -----------------------------
# Mouse click event
# -----------------------------
def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = map(int, img[y, x])

        color = detect_color(b, g, r)

        cv2.rectangle(img, (20, 20), (400, 60), (b, g, r), -1)
        cv2.putText(
            img,
            f"{color.upper()}  R={r} G={g} B={b}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

# -----------------------------
# Display window
# -----------------------------
cv2.namedWindow("Color Detection")
cv2.setMouseCallback("Color Detection", click_event)

while True:
    cv2.imshow("Color Detection", img)
    if cv2.waitKey(20) & 0xFF == 27:  # ESC
        break

cv2.destroyAllWindows()
