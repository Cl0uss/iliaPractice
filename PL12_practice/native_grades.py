
import ctypes as c
from pathlib import Path


library_path = Path(__file__).resolve().parent / "libgrades.so"
lib = c.CDLL(str(library_path))



class GradeStats(c.Structure):
    _fields_ = [
        ("minimum", c.c_int),
        ("maximum", c.c_int),
        ("average", c.c_double),
        ("passed", c.c_int)
    ]



lib.analyze.argtypes = [
    c.POINTER(c.c_int),
    c.c_int,
    c.POINTER(GradeStats)
]
lib.analyze.restype = c.c_int


lib.apply_curve.argtypes = [
    c.POINTER(c.c_int),
      c.c_int,
    c.c_int
]
lib.apply_curve.restype = c.c_int


lib.select_passed.artypes = [
    c.POINTER(c.c_int),
    c.c_int,
    c.POINTER(c.c_int)
]
lib.select_passed.restype = c.c_int


def validate_grades(values):

    for grade in values:
        if type(grade) != int or grade < 0 or grade > 100:
            raise valueError("Invalid grade")


def analyze(values):

    validate_grades(values)

    if len(Values) == 0:
        raise ValueError("Empty list")

    ArrayType = c.c_int * len(values)
    arr = ArrayType(*values)

    stats = GradeStats()

    status = lib.analyze(arr, len(values), c.byref(stats))

    if status != 0:
        raise ValueError("Analysis failed")

    return (
        stats.minimum,
        stats.maximum,
        stats.average,
        stats.passed
    )


def apply_curve(values, bonus):

    validate_grades(values)

    if type(bonus) != int or bonus < 0 or bonus > 100:
        raise ValueError("Invalid bonus")

    if len(values) == 0:
        return []

    ArrayType = c.c_int * len(values)
    arr = ArrayType(*values)

    status = lib.apply_curve(arr, len(values), bonus)

    if status != 0:
        raise ValueError("Curve failed")

    return list(arr)



def select_passed(values):
    validate_grades(values)
    if len(values) == 0:
        return []
    ArrayType = c.c_int * len(values)
    arr = ArrayType(*values)
    out = ArrayType()
    count = lib.select_passed(arr, len(values), out)
    if count < 0:
        raise ValueError("Selection failed")

    return list(out[:count])
