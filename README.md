# Python Robotics Lab

A collection of hands-on Python exercises and mini-projects built while preparing for robotics and computer vision engineering.

## Structure

### Week 1 — Python Fundamentals
Core exercises focusing on data validation, defensive parsing, nested dictionaries, and basic `assert` tests:

- `week1/sensor_analyzer.py` — filters invalid distance sensor readings and computes summary statistics (`min`, `max`, `avg`, `rejected`).
- `week1/detection_parser.py` — parses noisy object detection logs, validates confidence thresholds, and counts detections per class.
- `week1/error_summarizer.py` — aggregates `ERROR` and `WARNING` log entries per robot device.

## How to Run

Make sure you have Python 3 installed, then run any script from the repository root:

```bash
python week1/sensor_analyzer.py
python week1/detection_parser.py
python week1/error_summarizer.py