# NEXMOTION | Development Environment Setup

## Bosch Future Mobility Challenge 2027

**Team:** Nexmotion  
**Development Phase:** Project Status 01  
**Last Update:** December 16, 2026

## 1. Objective

This document describes the development environment configuration, software installation and initial execution procedures for the BFMC autonomous vehicle project.

## 2. Development Tools

| Tool | Purpose |
|---|---|
| Windows PowerShell | Windows and WSL management |
| WSL | Linux development environment |
| Ubuntu | Operating system for development |
| Python | Software development |
| Git | Version control |
| GitHub | Repository and project documentation |
| Visual Studio Code | Source code editing |
| Node.js and npm | Dashboard execution |
| OpenCV | Computer vision experiments |
| NumPy | Numerical and image processing |
| Pytest | Automated software testing |
| Gazebo | Virtual vehicle simulation |

## 3. WSL Configuration

The Linux environment was accessed through Windows PowerShell.

```powershell
wsl --list --verbose
wsl -d Ubuntu
```

## 4. Ubuntu Environment Preparation

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install python3 python3-pip python3-venv git -y
```

## 5. Official BFMC Repository

The official Brain repository was used as the development baseline.

```bash
git clone --recurse-submodules https://github.com/ECC-BFMC/Brain.git
cd Brain
```

## 6. Python Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The virtual environment isolates the project dependencies.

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

## 8. Brain Software Execution

The Brain software was executed in development mode to investigate the system architecture and communication between software components.

```bash
source .venv/bin/activate
python main.py --dev
```

Development mode allows initial software testing without requiring the physical vehicle.

## 9. Dashboard Configuration

In a separate terminal, starting from the Brain repository:

```bash
cd src/dashboard/frontend
npm install
npm start
```

Dashboard access:

http://localhost:4200

The dashboard was used to investigate:

- Speed commands.
- Steering commands.
- Braking commands.
- System operating modes.
- Camera interface.
- Battery monitoring.
- IMU data.
- Serial communication.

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
| Development mode | Operational |
| Dashboard execution | Operational |

These results refer to the official Brain software tests and do not represent complete physical vehicle validation.

## 11. Computer Vision Environment

A separate experimental workspace was prepared for introductory image processing studies.

```bash
mkdir -p ../Nexmotion_Vision_Lab
cd ../Nexmotion_Vision_Lab
mkdir -p images videos scripts results
```

With the Python virtual environment activated:

```bash
python -c "import cv2, numpy; print(cv2.__version__); print(numpy.__version__)"
```

### Verified Libraries

| Library | Version |
|---|---|
| OpenCV | 5.1.0 |
| NumPy | 2.3.5 |

Initial learning activities included:

- Image acquisition.
- Grayscale conversion.
- Binary thresholding.
- Canny edge detection.

These experiments are preliminary learning activities, separate from the competition vehicle control implementation.

## 12. Simulation Environment

A separate Ubuntu 20.04 WSL environment was prepared for compatibility studies involving Gazebo Classic and ROS Noetic.

```powershell
wsl -d BFMC-Ubuntu20
```

Graphics acceleration was tested using:

```bash
glxinfo
glxgears
```

The graphics environment was successfully tested. Full Gazebo and ROS installation and integration remain subject to dependency availability and authorized network access.

## 13. Development Status

| Activity | Status |
|---|---|
| WSL environment configuration | Completed |
| Python environment configuration | Completed |
| Git and VS Code configuration | Completed |
| Brain repository configuration | Completed |
| Brain development mode execution | Completed |
| Dashboard execution | Completed |
| Automated software testing | Completed |
| Initial serial command analysis | Completed |
| OpenCV environment verification | Completed |
| Initial image processing studies | Completed |
| Graphics environment validation | Completed |
| Full Gazebo and ROS validation | Pending confirmation |
| Physical vehicle control validation | Pending confirmation |

## 14. Security and Version Control

Passwords, authentication tokens, internal network configurations and confidential information must not be uploaded to the repository.

The official BFMC software is acknowledged as the development baseline. Team-developed implementations and external learning assistance must be documented separately in accordance with competition rules.

## 15. Conclusion

The initial development environment was established, enabling software execution, automated testing, communication analysis and introductory computer vision studies.

This environment provides the foundation for subsequent vehicle integration, perception development and autonomous driving validation.

## References

- Official BFMC documentation
- Official BFMC Brain repository
- Python documentation
- OpenCV documentation
- Microsoft WSL documentation

---

NEXMOTION TEAM | BFMC 2027
