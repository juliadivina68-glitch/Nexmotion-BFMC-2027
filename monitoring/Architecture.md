# NEXMOTION | System Architecture

## Bosch Future Mobility Challenge 2027

**Team:** Nexmotion  
**Version:** 1.0  
**Last update:** December 15, 2026

---

## 1. System Overview

The Nexmotion project aims to develop an autonomous vehicle through the integration of embedded systems, computer vision, communication protocols and intelligent control algorithms.

The system is based on the official BFMC vehicle platform, combining high-level processing on the Raspberry Pi with low-level vehicle control on the STM32 microcontroller.

## 2. Hardware Architecture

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

## 3. Software Architecture

The software architecture is based on the official Brain repository, using Python, multiprocessing, multithreading and message-based communication.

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
| Computer Vision | Planned environmental perception |
| Decision and Control | Planned autonomous driving logic |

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

| Communication | Application |
|---|---|
| UART | Raspberry Pi and STM32 communication |
| Wi-Fi | Vehicle network access |
| WebSocket | Dashboard and backend communication |
| Message Queues | Internal software communication |
| PWM | Low-level actuator control |

## 5. Development Environment

The development environment supports software testing, system analysis and preliminary vehicle control validation.

| Technology | Application |
|---|---|
| WSL and Ubuntu | Linux development environment |
| Python | High-level software development |
| C++ and RTOS | Embedded vehicle control |
| Visual Studio Code | Source code development |
| Git and GitHub | Version control and documentation |
| OpenCV | Image processing studies |
| Pytest | Automated software testing |
| Gazebo | Virtual vehicle simulation |

## 6. Simulation Architecture

Gazebo was configured to support preliminary vehicle movement and steering tests in a virtual BFMC environment.

```mermaid
flowchart TD
    A[Development Computer] --> B[WSL Ubuntu]
    B --> C[Gazebo Simulator]
    C --> D[BFMC Virtual Track]
    C --> E[Virtual Vehicle]
    E --> F[Rear Wheel Control]
    E --> G[Steering Control]
    E --> H[Virtual Camera]
    I[Brain Software] -.->|Planned Integration| C
```

### Simulation Activities

- Gazebo environment configuration.
- BFMC virtual track visualization.
- Virtual vehicle model insertion.
- Rear wheel movement tests.
- Steering control tests.
- Preliminary vehicle dynamics evaluation.

The integration between Brain and Gazebo remains a future validation activity.

## 7. Computer Vision Architecture

The computer vision system will process camera images to identify road markings, traffic signs and obstacles.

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

Initial image processing studies were performed using Python and OpenCV. Autonomous lane detection and closed-loop vehicle control remain planned development activities.

## 8. Current Implementation Status

| Activity | Status |
|---|---|
| Development environment configuration | Completed |
| Official Brain software execution | Completed |
| Automated software testing | 304 passed - 100% |
| Dashboard operation | Completed |
| Dashboard-to-Serial Handler command tests | Completed |
| Hardware component study | Completed |
| UART communication study | Completed |
| Preliminary vehicle Wi-Fi access | Completed |
| Preliminary camera visualization | Completed |
| Gazebo configuration | Completed |
| Virtual track visualization | Completed |
| Virtual vehicle movement tests | Completed |
| Virtual steering tests | Completed |
| Initial image processing studies | Completed |
| Physical vehicle control validation | Pending validation |
| End-to-end physical UART validation | Pending validation |
| Brain and Gazebo integration | Planned |
| Autonomous driving algorithms | Planned |

## 9. Future System Development

The next development stages will focus on:

- Physical vehicle speed and steering validation.
- Raspberry Pi and STM32 communication validation.
- Camera calibration and image acquisition.
- Lane detection and traffic sign recognition.
- Obstacle detection and avoidance.
- Autonomous decision-making.
- Parking manoeuvres.
- Traffic server integration.
- Complete system integration and validation.

## 10. Technical References

- Official BFMC Brain repository:
  https://github.com/ECC-BFMC/Brain

- Official BFMC Simulator repository:
  https://github.com/ECC-BFMC/Simulator

- Nexmotion Project Plan:
  [Project Plan](project-plan.md)

- Nexmotion Technical Report 01.

---

**NEXMOTION TEAM**

Júlia Colasante | Davi Aredes | Rafaela Takamoto | Samuel Kovalski

Bosch Future Mobility Challenge 2027
