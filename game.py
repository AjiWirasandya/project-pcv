import cv2
import numpy as np
import random
import math
from collections import deque

# =====================================================
# MANUAL MORPHOLOGY
# =====================================================

def opening(mask):

    result = mask.copy()

    h, w = mask.shape

    for y in range(1, h - 1):
        for x in range(1, w - 1):

            if mask[y, x] == 255:

                area = mask[
                    y - 1:y + 2,
                    x - 1:x + 2
                ]

                if np.sum(area) < 255 * 3:
                    result[y, x] = 0

    return result


# =====================================================
# CAMERA
# =====================================================

# ubah ke 0 atau 1 sesuai kamera
cap = cv2.VideoCapture(1)

if not cap.isOpened():
    print("Camera gagal dibuka")
    exit()

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# =====================================================
# GAME VARIABLE
# =====================================================

score = 0

fruit_x = random.randint(50, 590)
fruit_y = -50
fruit_speed = 4

frame_count = 0

hand_positions = deque(maxlen=10)

attack = False
attack_timer = 0

ATTACK_DURATION = 5
SWIPE_THRESHOLD = 50

hand_x = 0
hand_y = 0

# =====================================================
# MAIN LOOP
# =====================================================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    hsv = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2HSV
    )

    # HSV milik temanmu
    lower_skin = np.array(
        [0, 20, 70],
        dtype=np.uint8
    )

    upper_skin = np.array(
        [20, 255, 255],
        dtype=np.uint8
    )

    mask = cv2.inRange(
        hsv,
        lower_skin,
        upper_skin
    )

    # =====================================
    # Morphology hanya tiap 5 frame
    # =====================================

    frame_count += 1

    if frame_count % 5 == 0:

        small_mask = cv2.resize(
            mask,
            (320, 240)
        )

        small_mask = opening(
            small_mask
        )

        mask = cv2.resize(
            small_mask,
            (640, 480)
        )

    # =====================================
    # FIND CONTOUR
    # =====================================

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    hand_detected = False

    if contours:

        largest = max(
            contours,
            key=cv2.contourArea
        )

        area = cv2.contourArea(
            largest
        )

        if area > 3000:

            hand_detected = True

            hull = cv2.convexHull(
                largest
            )

            cv2.drawContours(
                frame,
                [largest],
                -1,
                (0,255,0),
                2
            )

            cv2.drawContours(
                frame,
                [hull],
                -1,
                (255,0,0),
                2
            )

            M = cv2.moments(
                largest
            )

            if M["m00"] != 0:

                hand_x = int(
                    M["m10"] /
                    M["m00"]
                )

                hand_y = int(
                    M["m01"] /
                    M["m00"]
                )

                cv2.circle(
                    frame,
                    (hand_x, hand_y),
                    8,
                    (0,0,255),
                    -1
                )

                hand_positions.append(
                    (
                        hand_x,
                        hand_y
                    )
                )

    # =====================================
    # SWIPE DETECTION
    # =====================================

    swipe_speed = 0

    if len(hand_positions) >= 5:

        x1, y1 = hand_positions[0]
        x2, y2 = hand_positions[-1]

        dx = x2 - x1
        dy = y2 - y1

        swipe_speed = math.sqrt(
            dx * dx +
            dy * dy
        )

        if swipe_speed > SWIPE_THRESHOLD:

            attack = True
            attack_timer = ATTACK_DURATION

    if attack_timer > 0:

        attack_timer -= 1

    else:

        attack = False

    # =====================================
    # WEAPON
    # =====================================

    if hand_detected:

        cv2.line(
            frame,
            (hand_x, hand_y),
            (hand_x + 80, hand_y),
            (255,255,255),
            6
        )

    # =====================================
    # FRUIT
    # =====================================

    fruit_y += fruit_speed

    if fruit_y > 550:

        fruit_y = -50

        fruit_x = random.randint(
            50,
            590
        )

    cv2.circle(
        frame,
        (fruit_x, fruit_y),
        25,
        (0,0,255),
        -1
    )

    # =====================================
    # COLLISION
    # =====================================

    if hand_detected and attack:

        if (
            abs(hand_x - fruit_x) < 50
            and
            abs(hand_y - fruit_y) < 50
        ):

            score += 1

            fruit_y = -50

            fruit_x = random.randint(
                50,
                590
            )

    # =====================================
    # UI
    # =====================================

    cv2.putText(
        frame,
        f"Score : {score}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    status = (
        "SLASH"
        if attack
        else "IDLE"
    )

    cv2.putText(
        frame,
        status,
        (20,80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,255),
        2
    )

    cv2.putText(
        frame,
        f"Swipe:{int(swipe_speed)}",
        (20,120),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,0,0),
        2
    )

    cv2.imshow(
        "Hand Weapon Game",
        frame
    )

    key = cv2.waitKey(1)

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()