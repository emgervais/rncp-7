#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char **argv) 
{
    if (argc != 2) 
    {
        return 1;
    }

    int input = atoi(argv[1]);

    //check if the input matches the expected value (as we know)
    if (input == 423) 
    {

        char *args[] = {"/bin/sh", NULL};
        execv("/bin/sh", args);
    } else 
    {
        printf("Invalid input.\n");
    }

    return 0;
}

