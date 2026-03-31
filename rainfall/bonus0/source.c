#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define P_BUFFER_SIZE 4104
#define FIELD_SIZE    20

/* Read one line from stdin, strip newline, and copy up to FIELD_SIZE-1 bytes
 * into dest (always NUL-terminated). Prints a prompt before reading.
 * Returns 0 on success, -1 on EOF or error.
 */
int p(char *dest, const char *prompt) {
    char tmp[P_BUFFER_SIZE];

    if (prompt != NULL) {
        puts(prompt);
    }

    if (fgets(tmp, sizeof(tmp), stdin) == NULL) {
        return -1; /* EOF or error */
    }

    /* remove trailing newline if present */
    char *nl = strchr(tmp, '\n');
    if (nl) *nl = '\0';

    /* safely copy to dest, always NUL-terminated */
    /* copy up to FIELD_SIZE-1 characters */
    snprintf(dest, FIELD_SIZE, "%s", tmp);

    return 0;
}

/* Build a combined string: "<input1> <input2>" into outbuf.
 * outbuf_size is the size of the destination buffer provided by the caller.
 * Returns 0 on success, -1 on failure.
 */
int pp(char *outbuf, size_t outbuf_size) {
    char input1[FIELD_SIZE];
    char input2[FIELD_SIZE];

    if (p(input1, " - ") == -1) return -1;
    if (p(input2, " - ") == -1) return -1;

    /* safe concatenation: use snprintf to avoid overflow and ensure termination */
    /* Format: "<input1> <input2>" */
    if (snprintf(outbuf, outbuf_size, "%s %s", input1, input2) >= (int)outbuf_size) {
        /* result was truncated */
        return -1;
    }

    return 0;
}

int main(void) {
    char str[54]; /* caller-provided buffer size from original code */

    if (pp(str, sizeof(str)) == -1) {
        fprintf(stderr, "input error or output truncated\n");
        return EXIT_FAILURE;
    }

    puts(str);
    return EXIT_SUCCESS;
}
