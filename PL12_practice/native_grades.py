import ctypes as c
from pathlib import Path


class GradeStats(c.Structure):
    _fields_ = [('minimum', c.c_int), ('maximum', c.c_int),
                ('average', c.c_double), ('passed', c.c_int)]


lib = c.CDLL(str(Path(__file__).resolve().parent / 'libgrades.so'))
IntPtr = c.POINTER(c.c_int)
lib.analyze.argtypes = [IntPtr, c.c_int, c.POINTER(GradeStats)]
lib.analyze.restype = c.c_int
lib.apply_curve.argtypes = [IntPtr, c.c_int, c.c_int]
lib.apply_curve.restype = c.c_int
lib.select_passed.argtypes = [IntPtr, c.c_int, IntPtr]
lib.select_passed.restype = c.c_int


def make_array(values):
    for grade in values:
        if type(grade) is not int or not 0 <= grade <= 100:
            raise ValueError('Grades must be integers from 0 to 100')
    return (c.c_int * len(values))(*values)


def analyze(values):
    arr = make_array(values)
    stats = GradeStats()
    if lib.analyze(arr, len(arr), c.byref(stats)) != 0:
        raise ValueError('Cannot analyze an empty list')
    return (stats.minimum, stats.maximum, stats.average, stats.passed)


def apply_curve(values, bonus):
    if type(bonus) is not int or not 0 <= bonus <= 100:
        raise ValueError('Bonus must be an integer from 0 to 100')
    arr = make_array(values)
    if lib.apply_curve(arr, len(arr), bonus) != 0:
        raise ValueError('Invalid curve')
    return list(arr)


def select_passed(values):
    arr = make_array(values)
    out = (c.c_int * len(arr))()
    count = lib.select_passed(arr, len(arr), out)
    if count < 0:
        raise ValueError('Invalid length')
    return list(out[:count])
