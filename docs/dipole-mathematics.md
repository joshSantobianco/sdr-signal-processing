# Dipole antenna mathematics

For an electromagnetic wave in free space, wavelength is related to frequency by:

$
\lambda = \frac{c}{f}
$

Using the approximation c = 3.0 × 10⁸ m/s, with frequency entered in MHz:

$
\lambda_{\mathrm{m}} = \frac{300}{f_{\mathrm{MHz}}}
$

A theoretical half-wave dipole consists of two quarter-wave elements.

- Full wavelength: λ meters.
- Total dipole length: λ / 2 meters.
- Individual element length: (λ / 4) × 100 centimeters.

## Worked example

For 100 MHz:

| Quantity | Calculation | Result |
|---|---|---:|
| Full wavelength | 300 / 100 | 3.00 m |
| Total dipole length | 3 / 2 | 1.50 m |
| Individual element | 3 / 4 × 100 | 75.00 cm |

Doubling the frequency halves all three dimensions. The automated tests check this inverse relationship and the known example.

## Limitations

The results are nominal theoretical dimensions, not measured resonant antenna lengths. Element diameter, end effects, nearby objects, feed arrangement and installation conditions may alter real-world behavior. The approximation of the speed of light also introduces a small numerical difference from its exact vacuum value.

Only ordinary positive, finite radio frequencies are intended. The program does not model impedance, bandwidth, propagation through other media, or floating-point limits at extreme nonphysical frequencies. No hardware measurement results are claimed.
