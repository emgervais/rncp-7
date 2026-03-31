#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

char pass[80]; 

void m(void) {
    printf("%s - %d\n", pass, time(0));
}

// Vulnerable main function
int main(int argc, char **argv) {
    char *ptr1;
    char *ptr2;
    FILE *fs;

    ptr1 = (char *)malloc(8);
    *ptr1 = 1;

    ptr2 = (char *)malloc(8);
    *ptr2 = 2;

 //treat s1[1] and s2[1] as memory addresses
    strcpy((char *)ptr1[1], argv[1]);
    strcpy((char *)ptr2[1], argv[2]);

    fs = fopen("/home/user/level8/.pass", "r");
    fgets(pass, 68, fs);
    puts("~~");

    return 0;
}
