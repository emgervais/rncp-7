#include <stdio.h>
#include <string.h>

int p(void) 
{
    char s[76];

    fflush(stdout);
    gets(s);

    //check if the return address is in the stack area
    if ((*(void **)s & 0xb0000000) == 0xb0000000) {
        printf("Stack address detected: %p\n", *(void **)s);
        _exit(1);
    }

    puts(s);
    strdup(s);
    return 0;
}

int main(void) 
{
    p();
    return 0;
}
