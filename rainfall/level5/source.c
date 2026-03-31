#include <stdio.h>

void open_shell(void)
{
  system("/bin/sh");
  _exit(1);
}

//vulnarable func
void n(void)
{
  char input[520];

  fgets(input, 512, stdin);
  printf(input);
  exit(1);
}

int main(void)
{
  n();
  return 0;
}