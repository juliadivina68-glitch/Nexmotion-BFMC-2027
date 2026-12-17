
# NEXMOTION | System Architecture

## Bosch Future Mobility Challenge 2027

**Team:** Nexmotion  
**Version:** 1.1  
**Last update:** December 17, 2026  
**Current milestone:** Project Status 01  
**Technical status:** Main objective successfully achieved

---

## 1. System Overview

The Nexmotion project aims to develop an autonomous vehicle through the integration of embedded systems, computer vision, artificial intelligence, communication protocols and intelligent control algorithms.

The system is based on the official BFMC vehicle platform, combining high-level processing on the Raspberry Pi with low-level vehicle control on the STM32 microcontroller.

The initial development phase successfully established the software environment, validated the official Brain software and demonstrated basic physical vehicle control.

The next development phase will focus on integrating environmental perception with autonomous vehicle control.

### 1.1 Team Members and Technical Responsibilities

All Nexmotion team members are Mechatronics students.

| Team Member | Role | Technical Responsibilities |
|---|---|---|
| Júlia Colasante | Software Developer | Python programming, Brain software development, communication interfaces, software integration, testing and technical documentation. |
| Davi Aredes | Team Leader and AI Developer | Team coordination, artificial intelligence, computer vision, autonomous decision-making and algorithm development. |
| Rafaela Takamoto | Mechanical and Electronic Systems | Vehicle assembly, mechanical systems, sensors, steering systems and physical vehicle testing. |
| Samuel Kovalski | Mechanical and Electronic Systems | Embedded systems, Raspberry Pi, STM32, electrical connections, actuators and hardware integration. |

All team members collaborate on system integration, troubleshooting, vehicle validation and continuous improvement.

## 2. Hardware Architecture

The hardware architecture combines embedded processing, environmental perception, communication interfaces and vehicle actuation.

```mermaid
flowchart TD
    A[Camera] --> B[Raspberry Pi]
    C[Dashboard] <-->|Wi-Fi| B
    B <-->|UART| D[STM32 Nucleo]
    D --> E[Electronic Speed Controller]
    E --> F[BLDC Motor]
    D --> G[Steering Servo]
    H[IMU] --> D
    I[Battery and Power Distribution] -.-> B
    I -.-> D
    I -.-> E
    I -.-> G
```

### Hardware Components

| Component | Function |
|---|---|
| Raspberry Pi | High-level processing and decision-making |
| STM32 Nucleo | Low-level vehicle control |
| Camera | Environmental perception and image acquisition |
| BLDC Motor | Vehicle propulsion |
| ESC | Motor speed control |
| Steering Servo | Vehicle steering control |
| IMU | Motion and orientation measurements |
| Battery | Electrical power supply |
| Power Distribution Board | Electrical power distribution |

### Hardware Validation

Vehicle assembly and preliminary hardware studies were completed during Sprint 01.

Basic physical vehicle operation was successfully demonstrated and recorded as practical evidence of the team's development progress.

Further hardware calibration and detailed communication validation will continue during the next development phase.

## 3. Software Architecture

The software architecture is based on the official BFMC Brain repository, using Python, multiprocessing, multithreading and message-based communication.

The official software baseline was configured and successfully executed in development mode.

A total of 304 automated software tests were successfully completed, achieving a 100% pass rate.

```mermaid
flowchart TD
    A[main.py] --> B[Process Initialization]
    B --> C[Gateway and Message Queues]
    C <--> D[Camera Process]
    C <--> E[Dashboard Process]
    C <--> F[Serial Handler]
    C <--> G[State Machine]
    C <--> H[Traffic Communication]
    F <-->|UART| I[STM32]
    D -.-> J[Future Computer Vision Module]
    J -.-> K[Future Decision and Control Module]
    K -.-> C
```

### Software Components

| Module | Responsibility |
|---|---|
| Main | System initialization and process management |
| Gateway | Internal message distribution |
| Camera | Image acquisition and streaming |
| Dashboard | Monitoring and manual vehicle commands |
| Serial Handler | Communication with the STM32 |
| State Machine | Management of vehicle operating modes |
| Traffic Communication | Communication with external traffic services |
| Computer Vision | Environmental perception under development |
| Decision and Control | Planned autonomous driving logic |

### Software Validation Results

| Validation Activity | Result |
|---|---|
| Brain software initialization | Successful |
| Development mode execution | Successful |
| Automated software tests | 304/304 passed |
| Automated test pass rate | 100% |
| Dashboard operation | Successful |
| Internal command transmission | Validated in development mode |
| Serial Handler command processing | Validated in development mode |
| Basic physical vehicle operation | Successfully demonstrated |

The automated tests validate the tested software components and do not replace physical hardware validation.

## 4. Communication Architecture

Communication between the software and hardware components enables vehicle monitoring, command transmission and sensor feedback.

```mermaid
flowchart LR
    A[Dashboard] <-->|WebSocket| B[Brain]
    B <-->|UART| C[STM32]
    C --> D[Motor and Steering]
    E[Camera] --> B
    F[IMU] --> C
    G[Traffic Server] -.-> B
```

### Communication Protocols

| Communication | Application |
|---|---|
| UART | Raspberry Pi and STM32 communication |
| Wi-Fi | Vehicle network access |
| WebSocket | Dashboard and backend communication |
| Message Queues | Internal software communication |
| PWM | Low-level actuator control |

### Communication Validation

Preliminary Dashboard-to-Serial Handler command tests were successfully performed in development mode.

The team studied the communication flow between high-level software and low-level embedded control, including speed, steering and braking commands.

Detailed end-to-end UART communication measurements and hardware interface validation will continue during the next development phase.

## 5. Development Environment

The development environment supports software testing, system analysis, virtual simulation and physical vehicle control validation.

| Technology | Application |
|---|---|
| WSL and Ubuntu | Linux development environment |
| Windows PowerShell | Environment configuration and system management |
| Python | High-level software development |
| C++ and RTOS | Embedded vehicle control |
| Visual Studio Code | Source code development |
| Git and GitHub | Version control and documentation |
| OpenCV | Computer vision and image processing studies |
| Pytest | Automated software testing |
| Gazebo | Virtual vehicle simulation |

### Official Software Baseline

The official BFMC Brain software used during Sprint 01 is documented in the Nexmotion GitHub repository.

The original software baseline is maintained separately from team-developed software and experimental implementations.

- [Official Software Baseline](../baseline/README.md)
- [Environment Setup](../docs/environment-setup.md)
- [Testing Procedures](../docs/testing-procedures.md)
- [Nexmotion Source Code](../src/)

## 6. Simulation Architecture

Gazebo was configured to support preliminary vehicle movement and steering tests in a virtual BFMC environment.

The virtual environment supports the study of vehicle behaviour, control commands and future autonomous driving strategies.

```mermaid
flowchart TD
    A[Development Computer] --> B[WSL Ubuntu]
    B --> C[Gazebo Simulator]
    C --> D[BFMC Virtual Track]
    C --> E[Virtual Vehicle]
    E --> F[Rear Wheel Control]
    E --> G[Steering Control]
    E --> H[Virtual Camera]
    I[Brain Software] -.->|Integration under testing| C
```

### Simulation Activities

- Gazebo environment configuration.
- BFMC virtual track visualization.
- Virtual vehicle model insertion.
- Preliminary rear wheel movement tests.
- Preliminary steering control tests.
- Initial vehicle dynamics evaluation.
- Brain and Gazebo integration studies.

### Brain and Gazebo Integration Status

The integration between the Brain software and the Gazebo simulator is currently under development and testing.

Preliminary virtual vehicle movement and steering experiments have been conducted independently within the simulation environment.

Full communication between Brain and Gazebo, including integrated speed commands, steering commands and virtual sensor feedback, remains under validation.

This activity will continue during Sprint 02.

The simulation environment complements physical vehicle testing and does not replace real-world validation.

## 7. Computer Vision Architecture

The computer vision system will process camera images to identify road markings, traffic signs and obstacles.

Initial image processing studies were successfully performed using Python and OpenCV during Sprint 01.

```mermaid
flowchart TD
    A[Camera Image] --> B[Image Acquisition]
    B --> C[Grayscale Conversion]
    C --> D[Image Thresholding]
    D --> E[Edge Detection]
    E -.-> F[Lane Detection]
    F -.-> G[Decision and Control]
    G -.-> H[Steering and Speed Commands]
```

### Computer Vision Development Status

| Activity | Status |
|---|---|
| Python and OpenCV configuration | Completed |
| Initial image acquisition studies | Completed |
| Grayscale conversion | Completed |
| Image thresholding | Completed |
| Edge detection studies | Completed |
| Autonomous lane detection | Planned for Sprint 02 |
| Traffic sign recognition | Planned for Sprint 02 |
| Obstacle detection | Planned |
| Real-time camera processing | Planned for Sprint 02 |
| Closed-loop vehicle control | Planned for Sprint 02 |

The initial image processing experiments established a technical foundation for future perception algorithms.

Autonomous lane detection, artificial intelligence integration and closed-loop vehicle control remain future development activities.

## 8. Current Implementation Status

### Sprint 01 - Initial Development

| Activity | Status |
|---|---|
| Development environment configuration | Completed |
| Official Brain software execution | Completed |
| Automated software testing | 304/304 passed - 100% |
| Dashboard operation | Completed |
| Dashboard-to-Serial Handler command tests | Completed in development mode |
| Vehicle hardware assembly | Completed |
| Hardware component study | Completed |
| Raspberry Pi and STM32 architecture study | Completed |
| UART communication study | Completed |
| Preliminary vehicle Wi-Fi access | Completed |
| Preliminary camera visualization | Completed |
| Gazebo configuration | Completed |
| Virtual track visualization | Completed |
| Preliminary virtual vehicle movement tests | Completed |
| Preliminary virtual steering tests | Completed |
| Initial image processing studies | Completed |
| Basic physical vehicle control | Successfully demonstrated |
| Progress video recording | Completed |
| GitHub repository organization | Completed |
| Official software baseline documentation | Completed |
| System architecture documentation | Completed |
| Project development plan | Completed |
| Technical report | Completed |
| Detailed end-to-end physical UART validation | Further validation required |
| Brain and Gazebo integration | In progress - Testing phase |
| Autonomous driving algorithms | Planned |
| Official Project Status 01 submission | Pending final submission |

### 8.1 Sprint 01 Technical Results

The main technical objective of Sprint 01 was successfully achieved: basic physical vehicle control.

The Nexmotion team successfully established the development environment, configured the official BFMC software baseline, studied the vehicle hardware and validated the initial software architecture.

All 304 automated software tests passed successfully.

Basic physical vehicle operation was demonstrated and recorded as practical evidence of the team's technical progress.

The results achieved during Sprint 01 provide a technical foundation for the integration of computer vision, artificial intelligence and autonomous vehicle control during the upcoming development phases.

## 9. Future System Development

### Sprint 02 - Perception and Control

Deadline: February 1, 2027.

The next development phase will focus on establishing reliable communication between environmental perception and vehicle control.

| Development Activity | Responsible Team Members |
|---|---|
| Brain and Gazebo integration | Júlia and Davi |
| Raspberry Pi and STM32 communication refinement | Júlia and Samuel |
| Camera integration and calibration | Júlia and Samuel |
| Lane detection and image processing | Júlia and Davi |
| Artificial intelligence development | Davi |
| Traffic sign recognition | Davi |
| Steering and speed control refinement | Júlia and Rafaela |
| Sensor data integration | Rafaela and Samuel |
| Mechanical and electronic adjustments | Rafaela and Samuel |
| Physical and virtual vehicle testing | All team members |
| Technical documentation and GitHub updates | All team members |

### Future Development Objectives

- Real-time camera image processing.
- Autonomous lane detection.
- Traffic sign recognition.
- Automatic steering and speed adjustments.
- Obstacle detection and avoidance.
- Autonomous decision-making.
- Parking manoeuvres.
- Traffic server integration.
- Complete system integration.
- Reliability and performance optimization.

## 10. Technical References

- Official BFMC Brain repository:  
  https://github.com/ECC-BFMC/Brain

- Official BFMC Shared repository:  
  https://github.com/ECC-BFMC/Shared

- Official BFMC Simulator repository:  
  https://github.com/ECC-BFMC/Simulator

- Nexmotion Project Plan:  
  [Project Plan](project-plan.md)

- Official Software Baseline:  
  [Baseline Documentation](../baseline/README.md)

- Nexmotion Source Code:  
  [Source Code](../src/)

- Nexmotion Technical Report 01:  
  [Report 01](../Project%20status/project%20status%201/report-1.pdf)

- Nexmotion Progress Video 01:  
  [Progress Video](../Project%20status/project%20status%201/progress-video-1.txt)

---

## Project Status Summary

| Indicator | Result |
|---|---|
| Sprint 01 technical objective | Successfully achieved |
| Automated software tests | 304/304 passed |
| Automated test pass rate | 100% |
| Basic physical vehicle control | Successfully demonstrated |
| Progress video recording | Completed |
| Brain and Gazebo integration | Testing phase |
| Autonomous driving development | Upcoming phase |
| Next milestone | Project Status 02 |
| Next deadline | February 1, 2027 |

---

**NEXMOTION TEAM**

Júlia Colasante | Davi Aredes | Rafaela Takamoto | Samuel Kovalski

Bosch Future Mobility Challenge 2027

**Document Version:** 1.1

**Last Update:** December 17, 2026.

