# Testing Strategy and Performance Benchmark

## 1. Testing Objectives

The objective is to evaluate the accuracy, stability, and reliability of the autonomous RC car system.

## 2. Simulation Testing

- Verify that the Start, Stop, and Reset buttons work correctly.
- Verify that the vehicle follows the driving lane.
- Check steering and speed calculations.
- Test the virtual camera and overlay.
- Verify CSV data recording.

## 3. Real Vehicle Testing

- Test camera video input.
- Verify lane center detection.
- Test steering and speed commands.
- Evaluate autonomous driving on straight and curved tracks.
- Test different lighting
## 4. Training Mechanism

- Adjust the steering and speed parameters using simulation experiments.
- Evaluate the driving algorithm using real RC car videos.
- Compare the detected lane center with the actual lane center.
- Improve the control parameters based on the results.
- Use separate videos for calibration and final testing.

## 5. Performance Benchmark

The following metrics will be measured:

- Average lane center error.
- Maximum lane center error.
- Average speed command.
- Steering stability.
- Frame processing rate.
- Lap completion time.
- Number of successful laps.
- Number of lane departures.

## 6. Acceptance Criteria

- Complete three consecutive laps without leaving the track.
- Generate valid steering and forward speed commands.
- Display the lane center and driving information.
- Record original and overlay videos.
- Export CSV data containing time, frame, wheel, and speed.

## 7. Test Results

Initial simulation and CSV export are operational. Full performance measurements and real vehicle test results will be documented after integration.
