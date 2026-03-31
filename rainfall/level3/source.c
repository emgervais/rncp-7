#include <stdio.h>
#include <string.h>

int obj_m = 0;

void v(void) 
{
    char buffer[76];
    
    
    fgets(buffer, sizeof(buffer), stdin);
    printf(buffer);
    
    if (obj_m == 64) 
    {
        system("/bin/sh");
    }
}

int main(void) 
{
    v();
    return 0;
}
