#include <iostream>
#include <cstring>
#include <cstdlib>
#include <unistd.h>

class N {
public:
    N(int value) : n(value) {}

    void setAnnotation(char *input) 
    {
       
        size_t len = strlen(input);
        memcpy(this->annotation, input, len);
    }

    virtual void print() 
    {
        std::cout << "Value is: " << n << std::endl;
    }

private:
    int n;
    char annotation[64];
};

int main(int argc, char **argv) 
{
    if (argc < 2)
        _exit(1);

    
    N *first = new N(5);
    N *second = new N(6);

    
    first->setAnnotation(argv[1]);

    
    second->print();

    return 0;
}
