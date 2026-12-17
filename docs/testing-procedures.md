# NEXMOTION | Testing Procedures

## Bosch Future Mobility Challenge 2027

**Team:** Nexmotion  
**Version:** 1.1  
**Project Phase:** Project Status 01  
**Status:** Initial Development Stage Successfully Completed  
**Last update:** December 17, 2026

---

## 1. Objective

This document describes the testing procedures, validation methods and technical results obtained during the initial development phase of the Nexmotion autonomous vehicle.

The main objective is to evaluate software functionality, communication between system components, virtual vehicle behaviour and preliminary physical vehicle control.

The first development stage was successfully completed, establishing the technical foundation for subsequent autonomous driving development.

## 2. Testing Environment

The following technologies and tools were used during the development and testing activities:

- Windows PowerShell
- WSL and Ubuntu
- Ubuntu 20.04 simulation environment
- Python
- Visual Studio Code
- Git and GitHub
- Official BFMC Brain software
- Angular Dashboard
- OpenCV
- NumPy
- Pytest
- Gazebo Classic
- Official BFMC Simulator
- Raspberry Pi
- STM32 Nucleo
- BFMC physical vehicle platform

## 3. Brain Software Validation

The official BFMC Brain software was successfully executed in development mode to evaluate its functionality without requiring a physical connection to the vehicle.

### Execution command

```bash
source .venv/bin/activate
python main.py --dev
```

### Evaluated components

- Main Flow
- Gateway
- Dashboard
- Serial Handler
- State Machine
- Camera Process
- Message Queues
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
| Test status | Successfully completed |

### Evaluated software areas

- Gateway communication.
- Dashboard functionality.
- Message conversion.
- Message handling.
- Serial communication simulation.
- System state transitions.
- Camera simulation.

The results confirmed that the tested software components operated according to the existing automated test specifications.

These results refer to the official BFMC Brain software baseline and do not constitute complete physical vehicle or autonomous driving validation.

## 5. Dashboard Validation

The Dashboard was successfully executed to evaluate the communication interface and vehicle control commands.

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

| Functionality | Status |
|---|---|
| Dashboard initialization | Completed |
| Manual driving mode | Tested |
| STOP mode | Tested |
| Speed commands | Tested |
| Steering commands | Tested |
| Braking commands | Tested |
| Simulated telemetry | Evaluated |
| Battery monitoring | Evaluated |
| IMU interface | Evaluated |
| Camera interface | Evaluated |

**Result:** Dashboard operation and command transmission were verified in development mode.

## 6. Serial Communication Testing

Communication between the Dashboard, Brain software and Serial Handler was evaluated through command transmission, source code analysis and runtime log inspection.

### Evaluated commands

| Command | Function | Status |
|---|---|---|
| Speed | Vehicle speed control | Tested |
| Steering | Steering angle control | Tested |
| Brake | Vehicle stopping command | Tested |
| KL | Vehicle operating state | Tested |
| VCD | Combined vehicle control command | Tested |
| IMU | Inertial data interface | Evaluated |
| Battery | Battery monitoring interface | Evaluated |
| Resource Monitor | System resource monitoring | Evaluated |

### Runtime Log Evidence

Examples of commands observed during development-mode testing:

```text
#kl:30;;
#instant:1;;
#battery:1;;
#imu:1;;
#resourceMonitor:1;;
#vcd:50;0;150;;
#vcd:50;100;150;;
#brake:0;;
```

The logs confirmed that vehicle control commands reached the Serial Handler.

System operating mode transitions between MANUAL and STOP were also observed.

**Result:** Command transmission was successfully verified in development mode.

Combined VCD command feedback and detailed physical UART communication require further validation.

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

### Image processing outputs

- trajeto_cinza.jpg
- trajeto_binario.png
- trajeto_bordas.png

### Source file

```text
src/01_image_processing.py
```

**Result:** Initial image processing studies were performed using a static track image.

These experiments provide a foundation for future lane detection, traffic sign recognition and autonomous vehicle perception.

A complete autonomous lane detection system has not yet been implemented.

## 8. Gazebo Simulation Testing

Gazebo Classic was successfully configured and executed using a separate Ubuntu 20.04 WSL environment.

The official BFMC virtual environment was used for preliminary vehicle simulation tests.

### Simulation environment access

```powershell
wsl -d BFMC-Ubuntu20
```

### Gazebo verification

```bash
gazebo --version
```

### Simulation communication analysis

```bash
gz topic -l
```

The simulation communication topics were inspected to understand vehicle control interfaces, camera data and model behaviour.

### Simulation results

| Test | Result |
|---|---|
| Gazebo initialization | Successful |
| BFMC virtual track visualization | Successful |
| Virtual vehicle model insertion | Successful |
| Rear wheel movement | Successful |
| Virtual steering response | Successful |
| Communication topic identification | Completed |
| Preliminary vehicle behaviour evaluation | Completed |
| Autonomous lane keeping | Planned |
| Brain and Gazebo integration | In progress |

The virtual vehicle successfully responded to preliminary movement and steering commands.

The tests were performed independently of the Brain software.

Full Brain and Gazebo integration is currently under development and will continue during Project Status 02.

## 9. Physical Vehicle Validation

The physical vehicle was assembled and prepared for preliminary testing using the official BFMC platform.

### Hardware and system activities

| Activity | Status |
|---|---|
| Vehicle assembly | Completed |
| Raspberry Pi architecture study | Completed |
| STM32 architecture study | Completed |
| UART communication study | Completed |
| Motor and ESC component study | Completed |
| Steering servo study | Completed |
| Vehicle Wi-Fi access | Preliminary tests completed |
| Dashboard monitoring | Preliminary tests completed |
| Camera visualization | Preliminary tests completed |
| Basic physical vehicle control | Successfully demonstrated |
| Progress video recording | Completed |
| Detailed end-to-end UART validation | Pending validation |
| Emergency stopping validation | Pending confirmation |
| Autonomous driving validation | Planned |

### Physical vehicle demonstration

The Nexmotion team successfully demonstrated basic physical vehicle movement using the initial BFMC software platform.

The demonstration was recorded as video evidence for Project Status 01.

**Result:** Basic physical vehicle control successfully demonstrated.

Detailed hardware communication, actuator calibration and autonomous driving functionality will be evaluated during subsequent development stages.

## 10. Testing Summary

| Test | Status |
|---|---|
| Development environment | Validated |
| Brain software execution | Validated |
| Automated software tests | 304 passed - 100% |
| Dashboard operation | Validated in development mode |
| Serial Handler communication | Validated in development mode |
| Speed command transmission | Tested |
| Steering command transmission | Tested |
| Braking command transmission | Tested |
| State Machine operation | Tested |
| OpenCV image processing | Initial tests performed |
| Gazebo installation and execution | Completed |
| Virtual track visualization | Completed |
| Virtual vehicle movement | Completed |
| Virtual steering control | Completed |
| Physical vehicle assembly | Completed |
| Basic physical vehicle control | Successfully demonstrated |
| Progress video recording | Completed |
| Detailed physical UART validation | Pending validation |
| Brain and Gazebo integration | In progress |
| Autonomous driving | Planned |

## 11. Technical Challenges

During the initial testing phase, the team encountered technical challenges involving:

- Corporate proxy authentication.
- Software repository access restrictions.
- Linux package dependencies.
- Gazebo version compatibility.
- Graphics environment configuration.
- Simulated vehicle feedback.
- External traffic server connectivity.

Despite these challenges, the team successfully established its development environment, executed the official software baseline, configured Gazebo and demonstrated basic physical vehicle control.

The remaining technical challenges will be investigated during the next development phase.

## 12. Evidence and Documentation

Testing evidence is documented through:

- Terminal outputs.
- Automated test results.
- Dashboard screenshots.
- Runtime logs.
- Image processing experiments.
- Gazebo simulation results.
- Physical vehicle photographs.
- Technical reports.
- Progress video.
- GitHub version history.

The Project Status 01 progress video demonstrates the initial development results and basic physical vehicle operation.

## 13. Team Responsibilities

All Nexmotion team members are Mechatronics students.

| Team Member | Responsibility |
|---|---|
| Davi Aredes | Team Leader and Artificial Intelligence |
| Júlia Colasante | Programming and Software Development |
| Rafaela Takamoto | Mechanical and Electronic Systems |
| Samuel Kovalski | Mechanical and Electronic Systems |

## 14. Next Testing Phase

Testing activities planned for Project Status 02 include:

- Brain and Gazebo integration.
- Detailed physical UART communication validation.
- Camera calibration.
- Real-time image acquisition.
- Lane detection.
- Traffic sign recognition.
- Steering and speed control refinement.
- Sensor data integration.
- Emergency stopping validation.
- Initial autonomous vehicle navigation.

## 15. Conclusion

The initial testing phase of the Nexmotion project was successfully completed.

The team successfully executed the official Brain software, completed 304 automated tests with a 100% success rate, investigated Dashboard and Serial Handler communication, performed introductory computer vision experiments and validated preliminary vehicle movement in Gazebo.

Basic physical vehicle control was also successfully demonstrated and documented through a progress video.

These achievements establish the technical foundation for the next development stage, which will focus on system integration, computer vision, intelligent control and autonomous driving.

Brain and Gazebo integration remains in progress and will continue during Project Status 02.

---

**NEXMOTION TEAM**

Júlia Colasante | Davi Aredes | Rafaela Takamoto | Samuel Kovalski

Bosch Future Mobility Challenge 2027

