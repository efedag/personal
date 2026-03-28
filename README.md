# DTMF Keypad & Signal Visualization

A Tkinter-based application for DTMF tone generation and signal plotting.

## Features

- **Task 1 — Signal Plots:** Visualize individual frequency components (f1, f2, f3) and their composite sum signal.
- **Task 2 — DTMF Keypad:** Click buttons or press keys (numpad / top-row digits) to generate and play DTMF tones with real-time waveform display.

## Requirements

- Python 3.8+
- numpy, matplotlib, sounddevice

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python hw1.py
```

## Technical Details

| Parameter | Value |
|---|---|
| Sampling Rate | 8000 Hz |
| Tone Duration | 300 ms |
| DTMF Layout | Standard 4x4 (0–9, A–D, *, #) |
| Base Frequency (f0) | 47 Hz |
