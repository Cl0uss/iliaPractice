from native_grades import analyze, apply_curve, select_passed

if __name__ == '__main__':
    grades = [45, 60, 98, 51, 30]
    print(analyze(grades))
    curved = apply_curve(grades, 10)
    print(curved)
    print(select_passed(curved))
    print(analyze(curved))
