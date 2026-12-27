# Autonomous RC Car

## Project Overview
This project focuses on developing an autonomous driving system for an RC car using computer vision, simulation, and control algorithms.

## Problem Definition
The main challenge is to enable an RC car to follow a driving lane automatically by processing camera video and calculating steering and speed commands.

## Project Objectives
- Detect the center of the driving lane.
- Calculate steering and speed commands.
- Develop a driving simulation.
- Develop a web application for visualization.
- Implement autonomous driving control.
- Record driving data in CSV format.
- Test and evaluate system performance.

## Project Scope
The project includes both a simulated environment and a real RC car. The system will process video frames, identify the lane center, and generate driving commands.

## Planned Technologies
- Python
- OpenCV
- HTML, CSS and JavaScript
- GitHub
- CSV

## Expected Results
The system should demonstrate autonomous lane following in simulation and on a real RC car, with recorded videos and measurable performance results.

## Project Status
Under development.
## Hardware Integration and Testing

- Reverse-engineered the camera UDP video protocol.
- Successfully decoded 295 H.264 video frames.
- Verified byte-for-byte video recovery in a local UDP test.
- Integrated video decoding with lane detection.
- Implemented steering and throttle packet generation.
- Successfully tested the software pipeline on 818 frames.
- Added lane rejection and simulated stop commands.

### Current Status

Software integration tests passed.
Live hardware control and autonomous track driving
are pending physical validation.

### Protocol Reference

https://github.com/lcgamboa/WL-Tech-FPV-CAR-6405

The private camera capture is not included in this repository.
## Autonomous Driving - Hardware Implementation

The project implements a camera-based autonomous RC car
using Python, OpenCV, PyAV and UDP communication.

### Implemented Features

- Real-time wireless camera streaming.
- H.264 video decoding.
- Dashed lane detection.
- Automatic steering control.
- Adaptive motor speed.
- Straight and curved track following.
- Automatic stop when lane detection is lost.
- Frame timeout and connection error diagnostics.
- Manual activation and maximum driving duration.

### Current Configuration

| Parameter | Value |
|---|---|
| Maximum speed command | 70% |
| Maximum driving duration | 60 seconds |
| Camera streaming duration | 80 seconds |
| Car IP address | 172.16.11.1 |

Speed percentages represent software control commands,
not measured vehicle speed.

### Installation

```bash
pip install -r requirements.txt
```

### Camera Test Mode

```bash
python autonomous_bench.py
```

### Autonomous Driving Mode

```bash
python autonomous_bench.py --bench
```

Press SPACE to activate driving and ESC to exit.
Use only in a supervised, obstacle-free test area.

### Test Results

- Offline pipeline test: 818 frames processed successfully.
- Wireless camera streaming: Successful.
- Physical steering and motor control: Successful.
- Straight track following: Successful in prototype testing.
- Right-turn track following: Successful in prototype testing.
- Automatic stopping: Observed during bench testing.

### Current Limitations

- Battery and Wi-Fi connection stability.
- Sensitivity to lighting and lane visibility.
- No dedicated obstacle detection.
- Full-duration driving and generalization to other
  tracks require additional testing.
## Final Testing and Results

### December 26, 2026
- Approximately 3 laps completed within 60 seconds.
- Successful autonomous following of the dashed center line.

### December 27, 2026
- Updated the lane detection algorithm for different track colors.
- Tested on white and pink tracks.
- Improved steering on sharp curves and S-shaped turns.
- Added support for white markings on dark surfaces (not physically verified).
- Improved filtering of external boundary lines.

### Demo Videos
The experimental videos demonstrate the autonomous RC car operating on different track layouts.

### Known Limitations
The vehicle may temporarily lose the center line during challenging curves, causing it to stop for safety.
