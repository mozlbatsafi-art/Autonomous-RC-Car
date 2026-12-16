
import cv2
import numpy as np

from lane_detection import detect_lane
from controller import calculate_control


def main():

    offset = 60

    frame = np.zeros((360, 640, 3), dtype=np.uint8)

    cv2.line(frame, (100 + offset, 360),
             (280 + offset, 150),
             (255, 255, 255), 8)

    cv2.line(frame, (540 + offset, 360),
             (360 + offset, 150),
             (255, 255, 255), 8)

    result, error = detect_lane(frame)

    wheel, speed = calculate_control(error)

    cv2.putText(result, f"Wheel: {wheel:.1f} deg",
                (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2)

    cv2.putText(result, f"Speed: {speed:.1f}%",
                (20, 120), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2)

    print("Lane Error:", error)
    print("Wheel:", wheel)
    print("Speed:", speed)

    cv2.imshow("Autonomous RC Car", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

