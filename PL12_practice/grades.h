
#pragma once

struct GradeStats {
    int minimum;
    int maximum;
    double average;
    int passed;
};

extern "C" {

    int analyze(const int* grades, int n, GradeStats* out);

    int apply_curve(int* grades, int n, int bonus);

    int select_passed(const int* grades, int n, int* out);

}
