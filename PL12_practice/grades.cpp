
#include "grades.h"
extern "C" {
int analyze(const int*  grades, int n, GradeStats* out) {

    if (n <= 0) {
        return -1;
    }

    int minimum =  grades[0];
    int maximum =  grades[0];
    int passed = 0;
    double sum = 0;

    for (int i = 0; i < n; i++) {

        if (grades[i] < minimum) {
            minimum = grades[i];
        }

        if (grades[i] > maximum) {
            maximum = grades[i];
        }

        sum += grades[i];

        if (grades[i] > 50) {
            passed++;
        }
    }

    out->minimum = minimum;
    out->maximum =  maximum;
    out->average = sum / n;
    out->passed = passed;

    return 0;
}

int apply_curve(int* grades, int n, int bonus) {

    if (n < 0 || bonus < 0 || bonus > 100) {
        return -1;
    }

    for (int i = 0; i < n; i++) {

        grades[i] += bonus;

        if (grades[i] > 100) {
            grades[i] = 100;
        }
    }

    return 0;
}

int select_passed(const int* grades, int n, int* out) {

    if (n <  0) {
        return -1;
    }

    if (n ==  0) {
        return 0;
    }

    int count =0;

    for (int i = 0; i < n; i++) {

        if (grades[i]  > 50) {
            out[count] =  grades[i];
            count++ ; 
        }
    }

    return count;
}
}

