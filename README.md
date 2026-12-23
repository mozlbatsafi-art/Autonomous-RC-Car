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
