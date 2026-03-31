#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int language;

void greetuser(char *str) {
    char buffer[88];

    if (language == 0) {
        strcpy(buffer, "Hello ");
    } else if (language == 1) {
        strcpy(buffer, "Hyvää päivää ");
    } else if (language == 2) {
        strcpy(buffer, "Goedemiddag! ");
    }

    strcat(buffer, str);
    puts(buffer);
}

int main(int argc, char **argv) {
    char buffer[80];
    char *lang_env;

    if (argc == 3) {
        bzero(buffer, 19);
        strncpy(buffer, argv[1], 40);
        strncpy(&buffer[40], argv[2], 32);

        lang_env = getenv("LANG");
        if (lang_env != NULL && lang_env[0] != 0) {
            if (memcmp(lang_env, "fi", 2) == 0) {
                language = 1;
            } else if (memcmp(lang_env, "nl", 2) == 0) {
                language = 2;
            }
        }

        char arg_for_greetuser[19];
        strncpy(arg_for_greetuser, buffer, 19);

        greetuser(arg_for_greetuser);
        return 0;
    }
    return 1;
}
