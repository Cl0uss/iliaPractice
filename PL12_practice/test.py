import ctypes as c
import importlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parent


class Stats(c.Structure):
    _fields_ = [('minimum', c.c_int), ('maximum', c.c_int),
                ('average', c.c_double), ('passed', c.c_int)]


class GradeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.folder = Path(tmp.name)
        for name in ('grades.h', 'grades.cpp', 'native_grades.py', 'main.py'):
            shutil.copy2(SOURCE / name, cls.folder / name)
        subprocess.run(['g++', '-std=c++17', '-Wall', '-Wextra', '-shared',
                        '-fPIC', 'grades.cpp', '-o', 'libgrades.so'],
                       cwd=cls.folder, check=True)
        cls.lib = c.CDLL(str(cls.folder / 'libgrades.so'))
        p = c.POINTER(c.c_int)
        for name, args in [('analyze', [p, c.c_int, c.POINTER(Stats)]),
                           ('apply_curve', [p, c.c_int, c.c_int]),
                           ('select_passed', [p, c.c_int, p])]:
            func = getattr(cls.lib, name)
            func.argtypes = args
            func.restype = c.c_int
        sys.path.insert(0, str(cls.folder))
        cls.addClassCleanup(sys.path.remove, str(cls.folder))

    def test_01_struct_output(self):
        for values, expected in [([45, 60, 98, 51, 30], (30, 98, 56.8, 3)),
                                 ([51], (51, 51, 51.0, 1)),
                                 ([0, 50], (0, 50, 25.0, 0))]:
            arr = (c.c_int * len(values))(*values)
            out = Stats()
            self.assertEqual(self.lib.analyze(arr, len(arr), c.byref(out)), 0)
            self.assertEqual((out.minimum, out.maximum, out.passed),
                             (expected[0], expected[1], expected[3]))
            self.assertAlmostEqual(out.average, expected[2])
            self.assertEqual(list(arr), values)
        self.assertEqual(self.lib.analyze(None, 0, c.byref(Stats())), -1)

    def test_02_in_place_array(self):
        arr = (c.c_int * 5)(45, 60, 98, 51, 30)
        self.assertEqual(self.lib.apply_curve(arr, 5, 10), 0)
        self.assertEqual(list(arr), [55, 70, 100, 61, 40])
        self.assertEqual(self.lib.apply_curve(arr, 5, -1), -1)
        self.assertEqual(list(arr), [55, 70, 100, 61, 40])
        self.assertEqual(self.lib.apply_curve(None, 0, 10), 0)
        self.assertEqual(self.lib.apply_curve(None, -1, 10), -1)

    def test_03_output_buffer(self):
        arr = (c.c_int * 5)(45, 60, 98, 51, 30)
        out = (c.c_int * 5)(-1, -1, -1, -1, -1)
        self.assertEqual(self.lib.select_passed(arr, 5, out), 3)
        self.assertEqual(list(out), [60, 98, 51, -1, -1])
        self.assertEqual(list(arr), [45, 60, 98, 51, 30])
        self.assertEqual(self.lib.select_passed(None, 0, None), 0)
        self.assertEqual(self.lib.select_passed(None, -1, None), -1)

    def test_04_python_wrapper(self):
        m = importlib.import_module('native_grades')
        self.assertEqual(m.analyze([45, 60, 98, 51, 30]), (30, 98, 56.8, 3))
        original = [45, 98]
        self.assertEqual(m.apply_curve(original, 10), [55, 100])
        self.assertEqual(original, [45, 98])
        self.assertEqual(m.select_passed([0, 51, 100, 50]), [51, 100])
        self.assertEqual(m.select_passed([]), [])
        self.assertEqual(m.apply_curve([], 10), [])
        for bad in ([], [-1], [101], [2.5]):
            with self.assertRaises(ValueError):
                m.analyze(bad)
        with self.assertRaises(ValueError):
            m.apply_curve([50], 101)
        with self.assertRaises(ValueError):
            m.select_passed([101])

    def test_05_application(self):
        import ast
        result = subprocess.run([sys.executable, 'main.py'], cwd=self.folder,
                                capture_output=True, text=True, check=True)
        self.assertEqual([ast.literal_eval(line) for line in result.stdout.splitlines()],
                         [(30, 98, 56.8, 3), [55, 70, 100, 61, 40],
                          [55, 70, 100, 61], (40, 100, 65.2, 4)])


if __name__ == '__main__':
    unittest.main(verbosity=2)
