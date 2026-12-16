import ctypes as c
import importlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parent


class InteroperabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Test fresh source files, not previously compiled binaries.
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.folder = Path(cls.tmp.name)
        for name in ('mathlib.c', 'native_math.py', 'main.py', 'build.py'):
            shutil.copy2(SOURCE / name, cls.folder / name)
        subprocess.run([
            'gcc', '-std=c11', '-Wall', '-Wextra', '-shared', '-fPIC',
            'mathlib.c', '-o', 'libmathlib.so'
        ], cwd=cls.folder, check=True)
        cls.lib = c.CDLL(str(cls.folder / 'libmathlib.so'))
        old_cwd = os.getcwd()
        os.chdir(cls.folder)
        cls.addClassCleanup(os.chdir, old_cwd)
        sys.path.insert(0, str(cls.folder))
        cls.addClassCleanup(sys.path.remove, str(cls.folder))

    def test_01_integer_functions(self):
        for name, cases in {
            'add': [(5, 7, 12), (-8, 3, -5), (0, 0, 0)],
            'subtract': [(5, 7, -2), (-8, -3, -5), (0, 4, -4)],
            'multiply': [(5, 7, 35), (-8, 3, -24), (0, 4, 0)],
        }.items():
            with self.subTest(function=name):
                func = getattr(self.lib, name)
                func.argtypes = [c.c_int, c.c_int]
                func.restype = c.c_int
                for a, b, expected in cases:
                    self.assertEqual(func(a, b), expected)

    def test_02_array_functions(self):
        for name, cases in {
            'total': [([4, 7, 9], 20), ([-8, 3, -2], -7), ([5], 5), ([], 0)],
            'maximum': [([4, 7, 9], 9), ([-8, -3, -2], -2), ([5], 5), ([7, 7], 7)],
        }.items():
            with self.subTest(function=name):
                func = getattr(self.lib, name)
                func.argtypes = [c.POINTER(c.c_int), c.c_int]
                func.restype = c.c_int
                for values, expected in cases:
                    arr = (c.c_int * len(values))(*values)
                    self.assertEqual(func(arr, len(arr)), expected)

    def test_03_python_wrapper(self):
        native = importlib.import_module('native_math')
        self.assertEqual(native.add(5, 7), 12)
        self.assertEqual(native.add(-9, 4), -5)
        self.assertEqual(native.total([4, 7, 9]), 20)
        self.assertEqual(native.total([-3, 3]), 0)
        self.assertEqual(native.total([]), 0)
        self.assertEqual(native.maximum([-8, -3, -2]), -2)
        self.assertEqual(native.maximum([5]), 5)
        with self.assertRaises(ValueError):
            native.maximum([])

    def test_04_cffi_extension(self):
        subprocess.run([sys.executable, 'build.py'], check=True)
        importlib.invalidate_caches()
        native = importlib.import_module('_native')
        self.assertEqual(native.lib.add(5, 7), 12)
        self.assertEqual(native.lib.add(-9, 4), -5)
        self.assertEqual(native.lib.add(0, 0), 0)

    def test_05_main_output(self):
        result = subprocess.run([sys.executable, 'main.py'], check=True,
                                capture_output=True, text=True)
        self.assertEqual(result.stdout.split(), ['12', '20', '9', '12'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
