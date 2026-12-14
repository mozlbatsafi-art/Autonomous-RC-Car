# Software Requirements Specification (SRS)

## 1. Introduction
The purpose of this project is to develop an autonomous driving system for an RC car using computer vision, simulation, and control algorithms.

## 2. System Description
The system processes video frames from a camera or simulation, detects the center of the driving lane, and calculates steering and speed commands.

## 3. Functional Requirements
- FR1: Receive video frames from the camera or simulation.
- FR2: Detect the driving lane.
- FR3: Calculate the center of the lane.
- FR4: Calculate steering commands.
- FR5: Calculate forward speed commands without reverse driving.
- FR6: Display an overlay showing the lane center, steering, and speed.
- FR7: Support autonomous driving in simulation.
- FR8: Support autonomous driving on the real RC car.
- FR9: Provide a web interface for visualization.
- FR10: Save driving data in CSV format.
- FR11: Record original and overlay videos at the original video frame rate.

## 4. Non-Functional Requirements
- The system should respond with minimal delay.
- The system should provide stable driving control.
- The interface should be simple and user-friendly.
- The code should be modular and maintainable.
- The system should support repeatable testing.

## 5. System Input
- Camera video.
- Simulation video.
- System configuration parameters.

## 6. System Output
- Lane center position.
- Steering commands.
- Speed commands.
- Original video.
- Overlay video.
- CSV file containing time, frame, wheel, and speed.

## 7. System Constraints
- The simulation should be as close as possible to the real RC car.
- Reverse driving is not required.
- Driving commands must be recorded at the original video frame rate.

## 8. Performance Evaluation
The system will be evaluated using lane-following accuracy, processing time, steering stability, and successful race completion.

## 9. Acceptance Criteria
The system should demonstrate autonomous lane following in simulation and on the real RC car, generate steering and speed commands, and successfully record the required videos and CSV data.
