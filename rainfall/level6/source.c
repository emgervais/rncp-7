#include <stdlib.h>
#include <stdio.h>
#include <string.h>

//print flag
void n(void) {
    system("/bin/cat /home/user/level7/.pass");
}


void nope(void) {
    puts("Nope");
}

int main(int argc, char **argv) {
    char *buffer;
    void (**func_ptr)(void);

    buffer = (char *)malloc(64);
    func_ptr = (void (**)(void))malloc(4);

    *func_ptr = nope;

    strcpy(buffer, argv[1]);//overflow
    (*func_ptr)();//h
    return 0;
}
