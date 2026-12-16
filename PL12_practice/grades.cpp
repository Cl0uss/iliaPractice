#include "grades.h"
using namespace std;

int analyze(const int* grades, int n, GradeStats* out) {
    if (n <= 0) return -1;
    out->minimum = grades[0];
    out->maximum = grades[0];
    out->passed = 0;
    double total = 0;
    for (int i = 0; i < n; i++) {
        if (grades[i] < out->minimum) out->minimum = grades[i];
        if (grades[i] > out->maximum) out->maximum = grades[i];
        if (grades[i] >= 51) out->passed++;
        total += grades[i];
    }
    out->average = total / n;
    return 0;
}

int apply_curve(int* grades, int n, int bonus) {
    if (n < 0 || bonus < 0 || bonus > 100) return -1;
    for (int i = 0; i < n; i++) {
        grades[i] += bonus;
        if (grades[i] > 100) grades[i] = 100;
    }
    return 0;
}

int select_passed(const int* grades, int n, int* out) {
    if (n < 0) return -1;
    int count = 0;
    for (int i = 0; i < n; i++) {
        if (grades[i] >= 51) {
            out[count] = grades[i];
            count++;
        }
    }
    return count;
}
