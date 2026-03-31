#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <errno.h>
#include <unistd.h>

int main(int argc, char **argv) {
    char buffer[40];
    long number;
    char *endptr;

    if (argc != 3) {
        return 1;
    }

    errno = 0;
    number = strtol(argv[1], &endptr, 10);
    if (errno != 0 || *endptr != '\0') {
        return 1;
    }

    if (number < 0 || number > 9) {
        return 1;
    }

    size_t to_copy = (size_t)number * 4;
    if (to_copy > sizeof(buffer)) {
        return 1;
    }

    size_t src_len = strlen(argv[2]);
    if (src_len < to_copy) {
        return 1;
    }

    memcpy(buffer, argv[2], to_copy);

    if (to_copy >= 4) {
        uint32_t first4;
        memcpy(&first4, buffer, sizeof(first4));
        if (first4 == (uint32_t)0x574f4c46u) {
            execl("/bin/sh", "sh", (char *)NULL);
            return 1;
        }
    }

    return 0;
}
