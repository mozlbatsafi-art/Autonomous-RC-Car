# Technical Review – Driving Simulators

## 1. Introduction
The purpose of this review is to examine existing driving simulators and identify a suitable simulation approach for our autonomous RC car project.

## 2. Existing Simulators

### Donkey Car Simulator
Donkey Car is designed for small autonomous vehicles. It supports camera-based driving, steering commands, speed control, and autonomous driving experiments.

### CARLA Simulator
CARLA is an open-source simulator for autonomous driving research. It provides realistic environments, vehicle models, cameras, and driving control. However, its complexity may exceed the requirements of our project.

### Webots
Webots is a robotics simulation platform that supports vehicle models, sensors, cameras, and programmable controllers.

## 3. Proposed Simulation

We propose developing a lightweight custom simulation inspired by the reviewed simulators.

The simulation will include:
- A virtual RC car.
- A driving track.
- A simulated front-facing camera.
- Lane center detection.
- Steering and speed control.
- Autonomous driving mode.
- Real-time visualization.
- Performance measurements.
- CSV data recording.

## 4. Selection Justification

A custom simulation provides flexibility, easier integration with the web application, and the ability to adjust the environment according to the real RC car and its driving conditions.

The simulation parameters will be adjusted after examining the real camera footage and vehicle behavior.

## 5. References

- Donkey Car: https://docs.donkeycar.com/guide/simulator/
- CARLA: https://carla.org/
- Webots: https://cyberbotics.com/
