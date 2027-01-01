import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from src.antenna_calculator import calculate_dipole, main


class TestCalculateDipole(unittest.TestCase):
    def test_known_frequency(self):
        full, half, element = calculate_dipole(100)
        self.assertAlmostEqual(full, 3.0)
        self.assertAlmostEqual(half, 1.5)
        self.assertAlmostEqual(element, 75.0)

    def test_fractional_frequency(self):
        full, half, element = calculate_dipole(162.550)
        self.assertAlmostEqual(full * 162.550, 300.0)
        self.assertAlmostEqual(half, full / 2)
        self.assertAlmostEqual(element, full * 25)

    def test_numeric_string(self):
        self.assertEqual(calculate_dipole("100"), calculate_dipole(100))
        self.assertEqual(calculate_dipole(" 145.5 "), calculate_dipole(145.5))

    def test_inverse_frequency_relationship(self):
        for low, high in zip(calculate_dipole(100), calculate_dipole(200)):
            self.assertAlmostEqual(low, 2 * high)

    def test_nonpositive_frequency(self):
        for frequency in (0, -1, "-100"):
            with self.subTest(frequency=frequency):
                with self.assertRaises(ValueError):
                    calculate_dipole(frequency)

    def test_nonfinite_frequency(self):
        for frequency in (float("nan"), float("inf"), float("-inf"), "nan"):
            with self.subTest(frequency=frequency):
                with self.assertRaises(ValueError):
                    calculate_dipole(frequency)

    def test_invalid_numeric_string(self):
        for frequency in ("", "MHz", "abc"):
            with self.subTest(frequency=frequency):
                with self.assertRaises(ValueError):
                    calculate_dipole(frequency)

    def test_cli_valid_input(self):
        with patch("builtins.input", return_value="100"):
            with redirect_stdout(io.StringIO()) as output:
                main()
        self.assertIn("3.0000 m", output.getvalue())
        self.assertIn("1.5000 m", output.getvalue())
        self.assertIn("75.00 cm", output.getvalue())

    def test_cli_invalid_input(self):
        with patch("builtins.input", side_effect=["0", "100"]):
            with redirect_stdout(io.StringIO()) as output:
                main()
    
        self.assertIn(
            "Frequency must be finite and greater than 0.",
            output.getvalue()
        )
        self.assertIn("3.0000 m", output.getvalue())


if __name__ == "__main__":
    unittest.main()
