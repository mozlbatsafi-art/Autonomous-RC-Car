
import os

os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;udp"

import cv2
import sys

from lane_detection import detect_lane
from controller import calculate_control


def main():

    source = "rtsp://172.16.11.1:554/live/ch00_1"

    if len(sys.argv) > 1:
        source = sys.argv[1]

    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("Connection failed")
        cap.release()
        return

    print("Camera connected")

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Video lost - STOP")
            break

        result, error = detect_lane(frame)

        wheel, speed = calculate_control(error)

        cv2.putText(result, f"Wheel: {wheel:.1f}",
                    (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

        cv2.putText(result, f"Speed: {speed:.1f}%",
                    (20, 120), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

        cv2.imshow("RC Car Live Camera", result)

        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

