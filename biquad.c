/* Filtre d'ordre 2 en temps réel, forme directe II transposée.
   Coefficients : scipy.signal.butter(2, 50, fs=1000, output="sos") */
#include <stdio.h>

typedef struct { float b0, b1, b2, a1, a2, z1, z2; } Biquad;

float biquad(Biquad *f, float x) {
    float y = f->b0 * x + f->z1;
    f->z1 = f->b1 * x - f->a1 * y + f->z2;
    f->z2 = f->b2 * x - f->a2 * y;
    return y;
}

int main(void) {
    Biquad f = {0.020083f, 0.040167f, 0.020083f, -1.561018f, 0.641352f, 0, 0};
    for (int n = 0; n < 30; n++) {
        float y = biquad(&f, 1.0f);               /* réponse à un échelon */
        if (n % 5 == 4) printf("n=%2d  y=%.4f\n", n + 1, y);
    }
    return 0;
}
