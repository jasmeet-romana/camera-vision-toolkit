
# Camera Calibration & Visual Tracking Toolkit

A lightweight computer vision project developed using Python,
OpenCV and NumPy.

The objective is to incrementally develop a toolkit for camera
calibration, image correction and basic visual tracking.

## Current Status

Early development - v0.1.0

## Implemented Features

- Synthetic checkerboard generation
- Image loading and grayscale conversion
- Checkerboard corner detection
- Visualisation of detected corners
- Saving processed images
- Basic error handling

## Requirements

- Python 3.10
- OpenCV
- NumPy

## Installation

Create a Python virtual environment and install the dependencies:

    python -m venv .venv

Activate the virtual environment before installing dependencies:

    python -m pip install -r requirements.txt

## Usage

Generate a sample checkerboard:

    python generate_checkerboard.py

Run checkerboard corner detection:

    python main.py

## Results

The generated checkerboard contains 10 x 7 squares,
corresponding to 9 x 6 internal corners.

### Input Image

![Checkerboard](images/checkerboard.png)

### Detection Result

![Detected Corners](output/detected_corners.png)

## Development Roadmap

- [x] Checkerboard generation
- [x] Checkerboard corner detection
- [ ] Camera calibration using multiple images
- [ ] Reprojection error calculation
- [ ] Image undistortion
- [ ] Basic object detection and tracking
- [ ] Automated testing
- [ ] Performance evaluation

## Project Status

This project is under active development.
