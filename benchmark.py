
import csv


def main():

    speeds = []
    wheels = []
    stopped = 0

    with open("driving_data.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            speed = float(row["speed"])
            wheel = float(row["wheel"])

            speeds.append(speed)
            wheels.append(abs(wheel))

            if speed == 0:
                stopped += 1

    total = len(speeds)

    if total == 0:
        print("No driving data")
        return

    detected = total - stopped
    rate = detected / total * 100

    report = (
        "PERFORMANCE BENCHMARK\n"
        "-----------------------------\n"
        f"Total Frames: {total}\n"
        f"Active Frames: {detected}\n"
        f"Stopped Frames: {stopped}\n"
        f"Active Frame Rate: {rate:.2f}%\n"
        f"Average Speed Command: {sum(speeds)/total:.2f}%\n"
        f"Maximum Speed Command: {max(speeds):.2f}%\n"
        f"Average Absolute Steering: {sum(wheels)/total:.2f} deg\n"
        f"Maximum Absolute Steering: {max(wheels):.2f} deg\n"
    )

    print(report)

    with open("benchmark_results.txt", "w") as file:
        file.write(report)


if __name__ == "__main__":
    main()

