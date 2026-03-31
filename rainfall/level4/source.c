#include <stdio.h>
#include <stdlib.h>
#include <string.h>

//gobal variable to overwrite
int target = 0;

void p(char *buffer) 
{
    printf(buffer);
}

void n() 
{
    char buffer[512];

    fgets(buffer, sizeof(buffer), stdin);

    p(buffer);

    if (target == 0x1025544) 
    {
        system("/bin/cat /home/user/level5/.pass");
    }
}

int main() 
{
    n();
    return 0;
}


