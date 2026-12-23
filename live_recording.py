
import os
import cv2
import csv
import time
import sys

from lane_detection import detect_lane
from controller import calculate_control

os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;udp"


def main():

    source = "rtsp://172.16.11.1:554/live/ch00_1"

    if len(sys.argv) > 1:
        source = sys.argv[1]

    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("Connection failed")
        cap.release()
        return

    frame_number = 0
    start_time = time.monotonic()

    with open("live_driving_data.csv", "w", newline="") as file:

        writer = csv.writer(file)
        writer.writerow(["time", "frame", "wheel", "speed"])

        try:
            while True:

                ret, frame = cap.read()

                if not ret:
                    print("Video ended or connection lost")
                    break

                result, error = detect_lane(frame)
                wheel, speed = calculate_control(error)

                elapsed = time.monotonic() - start_time

                writer.writerow([
                    round(elapsed, 3),
                    frame_number,
                    round(wheel, 2),
                    round(speed, 2)
                ])

                cv2.putText(result, f"Wheel: {wheel:.1f}",
                            (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                            1, (0, 255, 0), 2)

                cv2.putText(result, f"Speed: {speed:.1f}%",
                            (20, 120), cv2.FONT_HERSHEY_SIMPLEX,
                            1, (0, 255, 0), 2)

                cv2.imshow("RC Car Live Recording", result)

                frame_number += 1

                if cv2.waitKey(1) == 27:
                    break

        finally:
            cap.release()
            cv2.destroyAllWindows()

    print("Recording saved")
    print("Frames:", frame_number)


if __name__ == "__main__":
    main()

