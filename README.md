# SDR Signal Processing

An independent Python project exploring software-defined radio (SDR), radio-frequency mathematics, and digital signal processing.

## First project: dipole antenna calculator

The calculator converts a frequency in MHz into its theoretical free-space wavelength and the dimensions of a half-wave dipole antenna. It accepts integers, floats and numeric strings, rejects nonpositive or nonfinite frequencies, and can be used as a Python function or an interactive command-line program.

### Mathematical model

Using the approximation of the speed of light as 3.0 × 10⁸ m/s:

- Full wavelength (m) = 300 / frequency (MHz)
- Half wavelength (m) = full wavelength / 2
- Individual dipole element (cm) = full wavelength / 4 × 100

For a frequency of 100 MHz, the result is a 3.00 m wavelength, a 1.50 m total dipole length, and a 75.00 cm individual element.

See [dipole mathematics](docs/dipole-mathematics.md) for derivation and assumptions.

## Getting started

Requires Python 3.10 or newer. No third-party dependencies are needed.

```bash
git clone https://github.com/joshSantobianco/sdr-signal-processing.git
cd sdr-signal-processing
python src/antenna_calculator.py
```

Example interactive session:

```text
Enter frequency in MHz: 100
Full wavelength: 3.0000 m
Half wavelength: 1.5000 m
Individual dipole element length: 75.00 cm
```

To use the calculator programmatically:

```python
from src.antenna_calculator import calculate_dipole

full_m, half_m, element_cm = calculate_dipole(100)
```

## Testing

From the repository root, run:

```bash
python -m unittest discover -s tests -v
```

The tests cover a known numerical result, fractional and string inputs, the inverse frequency relationship, invalid inputs, and interactive use.

## Repository structure

```text
sdr-signal-processing/
├── README.md
├── .gitignore
├── src/
│   └── antenna_calculator.py
├── tests/
│   └── test_antenna_calculator.py
├── docs/
│   └── dipole-mathematics.md
└── experiments/
    └── README.md
```

## Scope and next steps

This initial project focuses on theoretical antenna dimensions. Real antenna resonance is affected by physical and environmental factors; these calculations are not a substitute for measurements.

The repository will expand incrementally to include documented, reproducible SDR experiments. Planned experiments are listed in [experiments](experiments/README.md); no hardware results are claimed yet.
