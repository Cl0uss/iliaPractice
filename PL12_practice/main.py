
from native_grades import analyze, apply_curve, select_passed

grades = [45, 60, 98, 51, 30]

print(analyze(grades))

new_grades = apply_curve(grades, 10)
print(new_grades)

passed_grades = select_passed(new_grades)
print(passed_grades)

print(analyze(new_grades))
