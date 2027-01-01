import math


def calculate_dipole(
    frequency_mhz: float | int | str
) -> tuple[float, float, float]:
    """
    Calculate theoretical wavelength and dipole antenna dimensions.

    Parameters
    ----------
    frequency_mhz : float, int, or str
        Frequency in MHz, expressed as a floating-point number,
        integer, or numeric string.

    Returns
    -------
    tuple of float
        Full wavelength in meters, half wavelength in meters,
        and individual dipole element length in centimeters,
        respectively.

    Raises
    ------
    ValueError
        If the input cannot be converted to a float or the
        frequency is nonfinite or nonpositive.

    Notes
    -----
    The speed of light is approximated as 3.0e8 m/s.

    The calculations assume electromagnetic wave propagation
    in free space. The dipole element length represents a
    theoretical quarter wavelength and does not account for
    antenna end effects or environmental conditions.
    """

    freq_float = float(frequency_mhz)

    if freq_float <= 0 or not math.isfinite(freq_float):
        raise ValueError("Frequency must be finite and greater than 0.")

    full_wavelength = 300.0 / freq_float
    half_wavelength = full_wavelength / 2
    dipole_length_cm = (half_wavelength / 2) * 100

    return full_wavelength, half_wavelength, dipole_length_cm


def main() -> None:
    """Prompt for a frequency and display theoretical dipole dimensions."""
    while True:
        try:
            frequency_mhz = input("Enter frequency in MHz: ")
            
            full_wavelength, half_wavelength, dipole_length_cm = calculate_dipole(
                frequency_mhz
            )
    
            print(f"Full wavelength: {full_wavelength:.4f} m")
            print(f"Half wavelength: {half_wavelength:.4f} m")
            print(f"Individual dipole element length: {dipole_length_cm:.2f} cm")

            break
            
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
