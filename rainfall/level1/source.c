#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void run() 
{
    system("/bin/sh");
}

int main() 
{
    char buffer[64];
    gets(buffer);
    return 0;
}

