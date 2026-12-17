# NEXMOTION | Project Status 01 — Testing Evidence

Bosch Future Mobility Challenge 2027  
Last update: December 17, 2026

This directory contains selected original screenshots from the Nexmotion team's development sessions. Screenshots have been cropped or redacted where necessary to remove workstation identifiers and unrelated interface elements. Test results and command output have not been modified.

## Automated software tests — December 7, 2026

| Evidence | Description |
|---|---|
| [Full Brain test suite](software-tests/01-full-brain-test-suite.png) | `python -m pytest -rs`: 304 passed in 18.89 seconds. |
| [Serial simulator tests](software-tests/02-serial-simulator-tests.png) | 19 passed in 2.55 seconds. |
| [Message converter tests](software-tests/03-message-converter-tests.png) | 9 passed in 0.72 seconds. |

The focused test runs are separate from the full suite; their counts must not be added to the 304 results. These tests concern the official Brain software baseline, not autonomous driving or physical hardware validation.

## Dashboard and serial command analysis — December 14, 2026

- [Operating mode log](dashboard/01-operating-mode-log.png): MANUAL and STOP mode transitions and camera resolution changes.
- [Manual mode interface](dashboard/02-manual-mode.png): Dashboard operation in the development environment.
- [Serial Handler log](dashboard/03-serial-handler-log.png): runtime command transmission and logging in development mode. This is not proof of physical UART communication.

## Initial computer vision experiments — December 14, 2026

- [Static track input](computer-vision/01-static-track-input.png): image used for the preliminary processing experiment.
- [Binary threshold result](computer-vision/02-binary-threshold-result.png): processed static image displayed in the development workspace.

These are screenshots of the experiment, not the original input or generated image files. They do not establish autonomous lane detection.

## Gazebo simulation — December 15, 2026

- [Virtual track](gazebo-simulation/01-virtual-track.png): loaded BFMC simulation environment.
- [Vehicle model](gazebo-simulation/02-vehicle-model.png): virtual vehicle on the track.
- [Vehicle position](gazebo-simulation/03-vehicle-position.png): virtual vehicle and track during simulation studies.
- [Rear wheel command log](gazebo-simulation/04-rear-wheel-command-log.png): direct Gazebo joint command experiments.

Brain-to-Gazebo integration remains in progress. The screenshots document preliminary simulation activities; static images alone do not demonstrate continuous motion or integrated autonomous control.

## Physical vehicle

The Project Status 01 progress video is documented separately in the project submission directory. This evidence collection does not independently validate end-to-end physical UART communication, emergency stopping or autonomous driving.

Official baseline: https://github.com/ECC-BFMC/Brain  
Official simulator: https://github.com/ECC-BFMC/Simulator
