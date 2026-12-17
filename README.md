# NEXMOTION | BFMC 2027

### Bosch Future Mobility Challenge 2027
### Autonomous Vehicle Development

![Competition](https://img.shields.io/badge/BFMC-2027-blue)
![Project Status](https://img.shields.io/badge/Project%20Status-01-success)
![Tests](https://img.shields.io/badge/Tests-304%20Passed-brightgreen)
![Development](https://img.shields.io/badge/Development-In%20Progress-orange)

---

## About Nexmotion

Nexmotion is a multidisciplinary team of Mechatronics students participating in the Bosch Future Mobility Challenge 2027.

Our objective is to develop an autonomous vehicle capable of navigating complex environments through the integration of embedded systems, artificial intelligence, computer vision, mechanical systems and intelligent vehicle control.

## Team Members

| Member | Responsibility |
|---|---|
| Davi Aredes | Team Leader and Artificial Intelligence |
| Júlia Colasante | Programming and Software Development |
| Rafaela Takamoto | Mechanical and Electronic Systems |
| Samuel Kovalski | Mechanical and Electronic Systems |

## Project Status 01

**Initial Development Stage: Successfully Completed**

### Main Achievements

- [x] Development environment configuration.
- [x] Official BFMC Brain software execution.
- [x] Execution of 304 automated tests with a 100% success rate.
- [x] Dashboard operation and communication tests.
- [x] Serial Handler command transmission tests.
- [x] Vehicle hardware assembly.
- [x] Raspberry Pi and STM32 architecture studies.
- [x] UART communication studies.
- [x] Gazebo simulator configuration.
- [x] Virtual track visualization.
- [x] Virtual vehicle movement and steering tests.
- [x] Initial OpenCV image processing studies.
- [x] Basic physical vehicle control demonstration.
- [x] Technical documentation preparation.
- [x] Progress video recording.

### Ongoing Development

- [ ] Brain and Gazebo integration.
- [ ] Detailed end-to-end UART validation.
- [ ] Camera calibration.
- [ ] Autonomous lane detection.
- [ ] Traffic sign recognition.
- [ ] Intelligent vehicle control.
- [ ] Complete autonomous driving validation.

## Technical Results

| Parameter | Result |
|---|---|
| Automated tests executed | 304 |
| Tests passed | 304 |
| Tests failed | 0 |
| Automated test success rate | 100% |
| Brain development mode | Operational |
| Dashboard | Operational |
| Gazebo simulation | Operational |
| Virtual vehicle control | Initial tests completed |
| Basic physical vehicle control | Successfully demonstrated |
| Brain and Gazebo integration | In progress |

## System Architecture

The vehicle architecture combines high-level software processing with embedded low-level control.

```mermaid
flowchart TD
    A[Camera] --> B[Raspberry Pi - Brain]
    C[Dashboard] <-->|Wi-Fi| B
    B <-->|UART| D[STM32 Nucleo]
    D --> E[ESC and BLDC Motor]
    D --> F[Steering Servo]
    G[IMU] --> D
    B -.->|Integration in progress| H[Gazebo Simulator]
```

## Technologies

- Python
- C++
- Raspberry Pi
- STM32
- UART
- OpenCV
- NumPy
- Gazebo Classic
- Angular
- WSL and Ubuntu
- Git and GitHub
- Visual Studio Code
- Pytest

## Repository Structure

| Directory | Description |
|---|---|
| [Project Status](./Project%20status/project%20status%201) | Official project delivery and documentation |
| [Baseline](./baseline) | Official BFMC software baseline and attribution |
| [Documentation](./docs) | Development environment and testing procedures |
| [Monitoring](./monitoring) | Project monitoring and progress records |
| [Source Code](./src) | Development experiments and source files |

## Technical Documentation

- [Project Status 01](./Project%20status/project%20status%201)
- [Technical Report 01](./Project%20status/project%20status%201/report-1.pdf)
- [Development Environment Setup](./docs/environment-setup.md)
- [Testing Procedures](./docs/testing-procedures.md)
- [Official Software Baseline](./baseline)

## Progress Video

### Project Status 01 - First Vehicle Control Demonstration

The progress video presents the initial development activities and demonstrates basic physical vehicle operation using the official BFMC software platform.

YouTube link: Pending publication.

## Project Roadmap

| Milestone | Deadline | Status |
|---|---|---|
| Project Status 01 | December 21, 2026 | Initial stage successfully completed |
| Project Status 02 | February 1, 2027 | In progress |
| Qualification | March 8, 2027 | Planned |
| Project Status 03 | April 12, 2027 | Planned |
| Final Competition | May 2027 | Planned |

## Acknowledgements

The Nexmotion team expresses its gratitude to:

- Bosch Future Mobility Challenge organizers.
- Bosch Romania.
- Thiago Croda.
- Lucas Dias.
- Henrique Dona.

We appreciate their support, technical guidance and encouragement throughout the development journey.

## Software Attribution

The initial software platform was provided by the official BFMC organizers.

- [Official BFMC Brain Repository](https://github.com/ECC-BFMC/Brain)
- [Official BFMC Simulator Repository](https://github.com/ECC-BFMC/Simulator)

Original software authorship, copyright and license notices are preserved.

Official baseline software is distinguished from team-developed implementations and experimental studies.

---

## NEXMOTION

**Engineering the Future of Autonomous Mobility.**

Bosch Future Mobility Challenge 2027

Last update: December 17, 2026.
