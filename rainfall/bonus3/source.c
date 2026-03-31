#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(int argc, char **argv) {
    FILE *end_pass;
    const char *flag_path = "/home/user/end/.pass";
    char buffer[66];
    char buffer2[66];

    if (argc != 2) return -1;

    end_pass = fopen(flag_path, "r");
    if (!end_pass) return -1;

    memset(buffer, 0, sizeof(buffer));
    if (fread(buffer, 1, 66, end_pass) < 1) {
        fclose(end_pass);
        return -1;
    }

    long nb = atol(argv[1]);
    if (nb < 0 || nb >= (long)sizeof(buffer)) {
        fclose(end_pass);
        return -1;
    }

    buffer[nb] = '\0';

    memset(buffer2, 0, sizeof(buffer2));
    fread(buffer2, 1, 65, end_pass);

    fclose(end_pass);

    if (strcmp(buffer, argv[1]) == 0) {
        execl("/bin/sh", "sh", (char *)NULL);
        return -1;
    } else {
        puts(buffer2);
    }

    return 0;
}
