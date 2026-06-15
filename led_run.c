#include <reg51.h>

void delay_ms(unsigned int ms) {
    unsigned int i, j;
    for (i = 0; i < ms; i++)
        for (j = 0; j < 120; j++);
}

void main() {
    unsigned char i;
    while (1) {
        for (i = 0; i < 8; i++) {
            P1 = ~(0x01 << i);
            delay_ms(500);
        }
    }
}