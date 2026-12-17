# NEXMOTION | Development Environment Setup

## Bosch Future Mobility Challenge 2027

**Team:** Nexmotion  
**Development Phase:** Project Status 01  
**Status:** Initial Development Stage Successfully Completed  
**Last Update:** December 17, 2026

---

## 1. Objective

This document describes the development environment configuration, software installation, initial execution procedures, simulation experiments and preliminary vehicle control validation for the Nexmotion autonomous vehicle project.

The first development stage established the technical foundation required for subsequent perception, control and autonomous driving development.

## 2. Development Tools

| Tool | Purpose |
|---|---|
| Windows PowerShell | Windows and WSL management |
| WSL | Linux development environment |
| Ubuntu | Operating system for development |
| Python | High-level software development |
| Git | Version control |
| GitHub | Repository and project documentation |
| Visual Studio Code | Source code editing |
| Node.js and npm | Dashboard execution |
| OpenCV | Computer vision experiments |
| NumPy | Numerical and image processing |
| Pytest | Automated software testing |
| Gazebo Classic | Virtual vehicle simulation |
| Raspberry Pi | High-level vehicle processing |
| STM32 Nucleo | Low-level vehicle control |

## 3. WSL Configuration

Two Linux development environments were used to support software development and simulation activities.

| Environment | Application |
|---|---|
| Ubuntu | Brain software, dashboard and computer vision |
| BFMC-Ubuntu20 | Gazebo simulation and compatibility studies |

The environments were accessed through Windows PowerShell.

```powershell
wsl --list --verbose
wsl -d Ubuntu
```

Simulation environment:

```powershell
wsl -d BFMC-Ubuntu20
```

## 4. Ubuntu Environment Preparation

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install python3 python3-pip python3-venv git -y
```

The development environment was prepared for Python execution, dependency management and version control.

## 5. Official BFMC Repository

The official Brain repository was used as the initial development baseline.

```bash
git clone --recurse-submodules https://github.com/ECC-BFMC/Brain.git
cd Brain
```

The original software baseline and its version information are documented separately in the repository.

## 6. Python Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The virtual environment isolates the project dependencies from the operating system.

## 7. Development Environment Verification

```bash
python --version
git --version
node --version
npm --version
```

Visual Studio Code can be opened using:

```bash
code .
```

The development tools were configured and used during the initial software testing activities.

## 8. Brain Software Execution

The Brain software was successfully executed in development mode to investigate system architecture and communication between software components.

```bash
source .venv/bin/activate
python main.py --dev
```

Development mode allows initial software testing without requiring the physical vehicle.

The following components were investigated:

- Gateway and message queues.
- State Machine.
- Dashboard Process.
- Camera Process.
- Serial Handler.
- Simulated serial communication.
- Speed, steering and braking commands.

## 9. Dashboard Configuration

In a separate terminal, starting from the Brain repository:

```bash
cd src/dashboard/frontend
npm install
npm start
```

Dashboard access:

http://localhost:4200

The dashboard was successfully executed and used to investigate:

- Speed commands.
- Steering commands.
- Braking commands.
- System operating modes.
- Camera interface.
- Battery monitoring.
- IMU data.
- Serial communication.

Communication between the Dashboard and Serial Handler was investigated through development-mode tests and runtime logs.

## 10. Automated Software Testing

From the Brain repository, with the virtual environment activated:

```bash
python -m pytest tests/ -o addopts=""
```

### Test Results

| Parameter | Result |
|---|---|
| Automated tests passed | 304 |
| Failed tests | 0 |
| Success rate | 100% |
| Brain development mode | Operational |
| Dashboard execution | Operational |
| Serial simulation | Tested |
| Gateway communication | Tested |

The automated tests refer to the official Brain software baseline and do not represent complete physical vehicle or autonomous driving validation.

## 11. Computer Vision Environment

A separate experimental workspace was prepared for introductory image processing studies.

```bash
mkdir -p ../Nexmotion_Vision_Lab
cd ../Nexmotion_Vision_Lab
mkdir -p images videos scripts results
```

With the Brain Python virtual environment activated:

```bash
python -c "import cv2, numpy; print(cv2.__version__); print(numpy.__version__)"
```

### Reported Library Versions

| Library | Version |
|---|---|
| OpenCV | 5.1.0 |
| NumPy | 2.3.5 |

Initial learning activities included:

- Image acquisition studies.
- Grayscale conversion.
- Binary thresholding.
- Canny edge detection studies.

These preliminary experiments provide the foundation for future lane detection, traffic sign recognition and autonomous vehicle perception.

## 12. Simulation Environment

A separate Ubuntu 20.04 WSL environment was prepared for Gazebo Classic simulation and ROS compatibility studies.

```powershell
wsl -d BFMC-Ubuntu20
```

Graphics environment testing:

```bash
glxinfo
glxgears
```

The official BFMC Simulator repository was retrieved for simulation experiments.

```bash
git clone https://github.com/ECC-BFMC/Simulator.git
```

Gazebo version verification:

```bash
gazebo --version
```

Available simulation communication topics were inspected using:

```bash
gz topic -l
```

### Simulation Results

| Activity | Status |
|---|---|
| Gazebo Classic configuration | Completed |
| Graphics environment testing | Completed |
| BFMC virtual track visualization | Completed |
| Virtual vehicle model insertion | Completed |
| Rear wheel movement tests | Completed |
| Virtual steering control tests | Completed |
| Simulation communication topic analysis | Completed |
| Full ROS integration | Pending validation |
| Brain and Gazebo integration | In progress |
| Autonomous virtual vehicle navigation | Planned |

The Gazebo simulator was successfully executed, allowing preliminary movement and steering tests with the virtual vehicle.

The Brain software and Gazebo simulator were tested independently. Their integration is currently under development and will continue during Project Status 02.

## 13. Physical Vehicle Development

The team completed vehicle assembly and studied the main electrical, mechanical and embedded system components.

Activities included:

- Raspberry Pi and STM32 architecture studies.
- Vehicle hardware assembly.
- Motor and steering servo analysis.
- UART communication studies.
- Preliminary vehicle Wi-Fi access.
- Dashboard monitoring.
- Preliminary camera visualization.
- Basic physical vehicle control demonstration.
- Progress video recording.

The physical vehicle successfully demonstrated basic movement using the initial software platform.

Detailed end-to-end UART validation, control calibration and autonomous driving remain subsequent development activities.

## 14. Development Challenges

During the initial development stage, the team encountered technical challenges related to:

- Corporate proxy authentication.
- External software repository access.
- Linux package dependencies.
- Gazebo version compatibility.
- Graphics environment configuration.
- Dashboard and simulated motion feedback.

The development environment was established and Gazebo simulation was successfully executed despite these limitations.

Remaining integration and communication challenges will be investigated during the next development stage.

## 15. Development Status

| Activity | Status |
|---|---|
| WSL environment configuration | Completed |
| Python environment configuration | Completed |
| Git and VS Code configuration | Completed |
| Brain repository configuration | Completed |
| Brain development mode execution | Completed |
| Dashboard execution | Completed |
| Execution of 304 automated tests | Completed |
| Initial serial command analysis | Completed |
| OpenCV environment verification | Completed |
| Initial image processing studies | Completed |
| Graphics environment validation | Completed |
| Gazebo simulator configuration | Completed |
| BFMC virtual track visualization | Completed |
| Virtual vehicle movement tests | Completed |
| Virtual steering control tests | Completed |
| Physical vehicle assembly | Completed |
| Basic physical vehicle control demonstration | Completed |
| Progress video recording | Completed |
| GitHub project documentation | Completed |
| Detailed physical UART validation | Pending validation |
| Brain and Gazebo integration | In progress |
| Autonomous driving implementation | Planned |

## 16. Team Responsibilities

All Nexmotion team members are Mechatronics students.

| Team Member | Responsibility |
|---|---|
| Davi Aredes | Team Leader and Artificial Intelligence |
| Júlia Colasante | Programming and Software Development |
| Rafaela Takamoto | Mechanical and Electronic Systems |
| Samuel Kovalski | Mechanical and Electronic Systems |

## 17. Security and Version Control

Passwords, authentication tokens, internal network configurations, personal credentials and confidential information must not be uploaded to the repository.

The official BFMC software is acknowledged as the development baseline.

Original copyright and license notices must be preserved.

Team-developed implementations, experimental studies and external learning assistance must be documented separately in accordance with competition rules.

## 18. Next Development Stage

The next development stage will focus on:

- Brain and Gazebo integration.
- Camera calibration.
- Lane detection and image processing.
- Traffic sign recognition.
- Speed and steering control refinement.
- Sensor data integration.
- Detailed hardware communication validation.
- Initial autonomous driving algorithms.

## 19. Conclusion

The initial development stage of the Nexmotion project was successfully completed.

The team established a functional development environment, executed the official Brain software, successfully completed 304 automated tests, operated the dashboard, configured the Gazebo simulator and demonstrated basic physical vehicle control.

The results establish a solid technical foundation for subsequent computer vision, intelligent control, system integration and autonomous driving development.

Brain and Gazebo integration remains in progress and will continue during Project Status 02.

## References

- [Official BFMC Brain Repository](https://github.com/ECC-BFMC/Brain)
- [Official BFMC Simulator Repository](https://github.com/ECC-BFMC/Simulator)
- Official BFMC Documentation
- Python Documentation
- OpenCV Documentation
- Microsoft WSL Documentation

---

**NEXMOTION TEAM | BFMC 2027**

Júlia Colasante | Davi Aredes | Rafaela Takamoto | Samuel Kovalski

