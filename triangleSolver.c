#include <stdio.h>
#include <math.h>
#include <conio.h> 
#define POHYBKA 0.00001
#define LOWER_LIMIT 0.001
#define UPPER_LIMIT 1000.0

int main() {       
        do {
        printf("This program calculates the area, perimeter, heights, medians and bisectors of a triangle given its three sides.\nThe program will continue to run until the ESC key is pressed.\nNon-integer values should be written with a decimal point.\n");
        printf("Computational accuracy: %g.\n", POHYBKA);
        float a, b, c;
        float area, perimeter, p, height_a, height_b, height_c, median_a, median_b, median_c, bisector_a, bisector_b, bisector_c;
        char valid=0;
        char next_symbol;
        while (!valid) {
            while (!valid) {
                printf("Enter side a (%g to %g): ", LOWER_LIMIT, UPPER_LIMIT);
                
                if (scanf("%f%c", &a, &next_symbol)==2 && next_symbol=='\n' && a >= LOWER_LIMIT && a <= UPPER_LIMIT) {
                    valid = 1;
                    continue;
                }
                printf("Invalid input. Value must be a number between %g and %g.\n", LOWER_LIMIT, UPPER_LIMIT);
                while (getchar() != '\n');
            }
            valid = 0;
            while (!valid) {
                printf("Enter side b (%g to %g): ", LOWER_LIMIT, UPPER_LIMIT);
                if (scanf("%f%c", &b, &next_symbol)==2 && next_symbol=='\n' && b >= LOWER_LIMIT && b <= UPPER_LIMIT) {
                    valid = 1;
                    continue;
                }
                printf("Invalid input. Value must be a number between %g and %g.\n", LOWER_LIMIT, UPPER_LIMIT);
                while (getchar() != '\n');
            }
            valid = 0;
            while (!valid) {
                printf("Enter side c (%g to %g): ", LOWER_LIMIT, UPPER_LIMIT);
                if (scanf("%f%c", &c, &next_symbol)==2 && next_symbol=='\n'  && c >= LOWER_LIMIT && c <= UPPER_LIMIT) {
                    valid = 1;
                    continue;
                }
                printf("Invalid input. Value must be a number between %g and %g.\n", LOWER_LIMIT, UPPER_LIMIT);
                while (getchar() != '\n');
            }
            valid = 0;
            if ((a + b > c + POHYBKA) && (a + c > b + POHYBKA) && (b + c > a + POHYBKA)) {
                valid = 1;
            } else {
                printf("\nThe entered sides (%g, %g, %g) do not form a valid triangle.\nPlease re-enter all sides.\n\n", a, b, c);
            }
        }
    perimeter = (a + b + c);
    p = perimeter / 2;
    area = sqrt((p) * ((p) - a) * ((p) - b) * ((p) - c));
    height_a = (2 * area) / a;
    height_b = (2 * area) / b;
    height_c = (2 * area) / c;
    median_a = sqrt(2 * b * b + 2 * c * c - a * a)/2;
    median_b = sqrt(2 * a * a + 2 * c * c - b * b)/2;
    median_c = sqrt(2 * a * a + 2 * b * b - c * c)/2;
    bisector_a = (2 * sqrt(b * c * p * ((p) - a))) / (b + c);
    bisector_b = (2 * sqrt(a * c * p * ((p) - b))) / (a + c);
    bisector_c = (2 * sqrt(a * b * p * ((p) - c))) / (a + b);        
    printf("Area: %f\n", area);   
    printf("Perimeter: %f\n", perimeter);
    printf("Height(a): %f\n", height_a);
    printf("Height(b): %f\n", height_b);
    printf("Height(c): %f\n", height_c);
    printf("Bisector(a): %f\n", bisector_a);
    printf("Bisector(b): %f\n", bisector_b);
    printf("Bisector(c): %f\n", bisector_c);
    printf("Median(a): %f\n", median_a);
    printf("Median(b): %f\n", median_b);
    printf("Median(c): %f\n", median_c);
    getch();
    } while (getch()!=27);
    return 0;
}