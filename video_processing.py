
import cv2
import csv

from lane_detection import detect_lane
from controller import calculate_control


def main():

    cap = cv2.VideoCapture("input.mp4")

    if not cap.isOpened():
        print("Cannot open video")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    if fps <= 0:
        cap.release()
        print("Invalid video FPS")
        return

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    original = cv2.VideoWriter(
        "original.mp4", fourcc, fps, (width, height)
    )

    overlay = cv2.VideoWriter(
        "overlay.mp4", fourcc, fps, (width, height)
    )

    if not original.isOpened() or not overlay.isOpened():
        cap.release()
        original.release()
        overlay.release()
        print("Cannot create output videos")
        return

    frame_number = 0

    with open("driving_data.csv", "w", newline="") as file:

        writer = csv.writer(file)
        writer.writerow(["time", "frame", "wheel", "speed"])

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            original.write(frame)

            result, error = detect_lane(frame.copy())

            wheel, speed = calculate_control(error)

            cv2.putText(result, f"Wheel: {wheel:.1f}",
                        (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

            cv2.putText(result, f"Speed: {speed:.1f}%",
                        (20, 120), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

            if error is None:
                cv2.putText(result, "LANE LOST - STOP",
                            (20, 160), cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0, 0, 255), 2)

            overlay.write(result)

            writer.writerow([
                round(frame_number / fps, 3),
                frame_number,
                round(wheel, 2),
                round(speed, 2)
            ])

            cv2.imshow("Autonomous RC Car", result)

            frame_number += 1

            if cv2.waitKey(max(1, int(1000 / fps))) == 27:
                break

    cap.release()
    original.release()
    overlay.release()

    cv2.destroyAllWindows()

    print("Video processing completed")
    print("Frames:", frame_number)


if __name__ == "__main__":
    main()

