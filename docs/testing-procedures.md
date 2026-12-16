# NEXMOTION | Testing Procedures

## Bosch Future Mobility Challenge 2027

**Team:** Nexmotion  
**Version:** 1.0  
**Project Phase:** Project Status 01  
**Last update:** December 16, 2026

---

## 1. Objective

This document describes the testing procedures, validation methods and preliminary results obtained during the initial development phase of the Nexmotion autonomous vehicle.

The main objective is to evaluate software functionality, communication between system components and readiness for physical vehicle integration.

## 2. Testing Environment

The following technologies and tools were used during the development and testing activities:

- Windows and WSL (Ubuntu)
- Python
- Visual Studio Code
- Git and GitHub
- Official BFMC Brain software
- Angular Dashboard
- OpenCV
- NumPy
- Pytest

## 3. Brain Software Validation

The official BFMC Brain software was executed in development mode to evaluate its functionality without requiring a physical connection to the vehicle.

### Execution command

```bash
python main.py --dev
```

### Evaluated components

- Main Flow
- Gateway
- Dashboard
- Serial Handler
- State Machine
- Simulated hardware interfaces

**Result:** Successfully executed in development mode.

## 4. Automated Software Testing

Automated tests were performed using the Pytest framework to evaluate the functionality of the official BFMC software.

### Execution command

```bash
python -m pytest tests/ -o addopts=""
```

### Results

| Parameter | Result |
|---|---|
| Total tests | 304 |
| Passed | 304 |
| Failed | 0 |
| Success rate | 100% |

The results confirmed that the tested software components operated according to the existing automated test specifications.

## 5. Dashboard Validation

The Dashboard was executed to evaluate the communication interface and vehicle control commands.

### Execution command

```bash
cd src/dashboard/frontend
npm start
```

### Local access

```text
http://localhost:4200
```

### Evaluated functionalities

- Dashboard initialization
- Manual driving mode
- STOP mode
- Speed commands
- Steering commands
- Braking commands
- Simulated telemetry
- Camera interface

**Result:** Dashboard operation and command transmission verified in development mode.

## 6. Serial Communication Testing

Communication between the Dashboard, Brain software and Serial Handler was evaluated through command transmission and runtime log analysis.

| Command | Function | Status |
|---|---|---|
| Speed | Vehicle speed control | Tested |
| Steering | Steering angle control | Tested |
| Brake | Vehicle stopping command | Tested |
| KL | Vehicle operating state | Tested |
| IMU | Inertial data interface | Evaluated |
| Battery | Battery monitoring interface | Evaluated |

**Result:** Command transmission to the Serial Handler was verified in development mode.

Physical UART communication with the STM32 requires separate hardware validation.

## 7. Image Processing Testing

Initial image processing experiments were performed using OpenCV to investigate techniques applicable to future autonomous driving development.

### Processing stages

1. Image acquisition from a static image file.
2. Grayscale conversion.
3. Binary thresholding.
4. Canny edge detection.
5. Processed image storage.

### Execution command

```bash
python scripts/01_image_processing.py
```

### Generated files

- trajeto_cinza.jpg
- trajeto_binario.png
- trajeto_bordas.png

### Source file

```text
src/01_image_processing.py
```

**Result:** Initial image processing techniques were evaluated using a static track image.

This experiment represents a preliminary learning activity and does not yet constitute a complete autonomous lane detection system.

## 8. Simulation Testing

Gazebo was identified as a simulation tool for evaluating virtual vehicle behaviour and track navigation.

The simulation validation scope includes:

- Virtual track visualization
- Vehicle movement
- Steering response
- Speed control
- Navigation behaviour
- Brain and simulator integration

Simulation results must be documented separately according to the tests effectively performed.

## 9. Physical Vehicle Validation

Physical vehicle testing is intended to verify the integration between software and hardware components.

### Validation criteria

- Raspberry Pi operation
- STM32 communication
- UART command transmission
- BLDC motor response
- Electronic Speed Controller operation
- Steering servo response
- Camera operation
- Emergency stopping functionality

**Status:** Final hardware validation to be confirmed.

## 10. Testing Summary

| Test | Status |
|---|---|
| Development environment | Validated |
| Brain software execution | Validated |
| Automated software tests | 304 passed |
| Dashboard operation | Validated in development mode |
| Serial Handler communication | Validated in development mode |
| Speed command transmission | Tested |
| Steering command transmission | Tested |
| Braking command transmission | Tested |
| OpenCV image processing | Initial tests performed |
| Gazebo simulation | Results to be confirmed |
| Physical vehicle control | To be confirmed |
| Brain and Gazebo integration | To be confirmed |

## 11. Evidence and Documentation

Testing evidence is documented through:

- Terminal outputs
- Automated test results
- Dashboard screenshots
- Runtime logs
- Image processing results
- Technical reports
- Progress videos
- GitHub version history

## 12. Conclusion

The initial testing phase established a software development baseline for the Nexmotion project.

The successful execution of 304 automated tests, Dashboard communication analysis and preliminary image processing experiments provides a foundation for subsequent hardware integration, perception development and autonomous vehicle control.

Further testing will focus on physical vehicle validation and progressive integration of autonomous driving functionalities.

---

**NEXMOTION Team | Bosch Future Mobility Challenge 2027**
