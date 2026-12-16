
# NEXMOTION | Official BFMC Software Baseline

## Bosch Future Mobility Challenge 2027

### 1. Overview

This directory documents the official BFMC Brain software used as the initial development baseline for the Nexmotion team.

The original software was provided by the BFMC organizers and used for environment configuration, software analysis and preliminary system validation.

### 2. Original Repositories

- Brain: https://github.com/ECC-BFMC/Brain
- Shared: https://github.com/ECC-BFMC/Shared

### 3. Baseline Version

Brain commit:

437a4890b500d190679aa03167cf7c32a3e7a469

Shared submodule commit:

2c144d6037aad97a065706187ff79f12008155c9

### 4. Initial Testing Activities

- WSL and Ubuntu environment configuration.
- Python virtual environment configuration.
- Brain execution in development mode.
- Dashboard operation and communication analysis.
- Execution of 304 successful automated tests.
- Simulated speed, steering and braking command analysis.
- UART communication and system architecture studies.

Physical vehicle control and end-to-end hardware communication remain pending validation.

### 5. Baseline Installation

To retrieve the original software and its submodules:

```bash
git clone --recurse-submodules https://github.com/ECC-BFMC/Brain.git
cd Brain
git checkout 437a4890b500d190679aa03167cf7c32a3e7a469
git submodule update --init --recursive
```

Additional environment configuration is documented in:

[Environment Setup](../docs/environment-setup.md)

[Testing Procedures](../docs/testing-procedures.md)

### 6. License and Attribution

The official Brain software is distributed under the BSD 3-Clause License.

Copyright (c) 2019, Bosch Engineering Center Cluj and BFMC organizers.

The original copyright and license notices must be preserved.

The Shared submodule is referenced through its official repository and is not redistributed here.

### 7. Nexmotion Development

The official baseline is distinguished from team-developed software, experimental studies and future autonomous driving implementations.

Team contributions and learning experiments are documented separately in the project repository.

---

**NEXMOTION TEAM**

Júlia Colasante | Davi Aredes | Rafaela Takamoto | Samuel Kovalski

Bosch Future Mobility Challenge 2027
