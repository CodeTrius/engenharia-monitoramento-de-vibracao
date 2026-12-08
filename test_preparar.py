import tempfile
import unittest
from pathlib import Path
import numpy as np
from scipy.io import savemat
from preparar import rms_windows


class RmsTests(unittest.TestCase):
    def run_signal(self, signal):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "97.mat"
            savemat(path, {"X097_DE_time": signal})
            return rms_windows(path,97)

    def test_rejeita_sinal_curto(self):
        with self.assertRaises(ValueError):
            self.run_signal(np.array([1.,2.]))

    def test_rejeita_nan(self):
        signal = np.ones(2048)
        signal[100] = np.nan
        with self.assertRaises(ValueError):
            self.run_signal(signal)

    def test_rms_centrado(self):
        np.testing.assert_allclose(self.run_signal(np.tile([1.,3.],1024)),[1.])


if __name__ == "__main__":
    unittest.main()
