# Cirrus SR22T Flight Route Planner

A flight route planning tool for Cirrus SR22T pilots based at KFWQ (Fort Madison Municipal Airport, Iowa).

## Features

- Calculate flight routes within specified time ranges
- Identify airports with on-field or nearby restaurants
- Highlight local attractions and points of interest
- Account for Cirrus SR22T performance characteristics

## Aircraft Specifications (Cirrus SR22T)

- Cruise Speed: 185 knots (213 mph)
- Range: ~1,000 nm
- Service Ceiling: 25,000 ft

## Usage

```bash
python flight_planner.py
```

This will display recommended destinations within 90 minutes of KFWQ, prioritizing airports with dining and attractions.

## Installation

```bash
pip install -r requirements.txt
```

## Output

The planner provides:
- Airport identifier and name
- Distance and estimated flight time
- On-field restaurants and FBOs
- Nearby attractions
- Runway information
