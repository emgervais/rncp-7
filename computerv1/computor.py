import sys
import re
from fractions import Fraction

def clean_and_concat(l, r):
    result = []
    
    for coefficient, degree in l:
        result.append([float(coefficient.replace(" ", "")), float(degree)])
    
    for coefficient, degree in r:
        result.append([float(coefficient.replace(" ", "")) * -1, float(degree)])
    
    return result

def split(input):
    term_pattern = re.compile(r'([+-]?\s*\d+(?:\.\d+)?)\s*\*\s*X\^(\d+)')

    lhs, rhs = input.split('=')
    lhs_terms = term_pattern.findall(lhs)
    rhs_terms = term_pattern.findall(rhs)
    
    terms = clean_and_concat(lhs_terms, rhs_terms)
    return terms

def reduce(terms):
    degree_groups = {}
    
    for coefficient, degree in terms:
        if degree < 0:
            print("ERROR")
        if degree in degree_groups:
            degree_groups[degree] += coefficient
        else:
            degree_groups[degree] = coefficient
    
    result = [[coefficient, degree] for degree, coefficient in degree_groups.items()]
    result.sort(key=lambda x: x[1])
    
    return result

def format_reduced(reduced):
    first = True
    result = ""
    for coefficient, degree in reduced:
        if not first:
            result += f" {'-' if coefficient < 0 else '+'} "
        coeff_str = f"{abs(coefficient):g}" if not first else f"{coefficient:g}"
        result += f"{coeff_str} * X^{int(degree)}"
        first = False
    return result + " = 0"

def degree0(terms):
    return float('inf') if terms[0][0] == 0 else None, None

def degree1(terms):
    a = 0
    b = 0 
    for coefficient, degree in terms:
        if degree == 1:
            a = coefficient
        elif degree == 0:
            b = coefficient
    if a == 0 and b == 0:
        return float('inf'), None
    elif a == 0:
        return None, None
    return -b / a, None
def degree2(terms):
    a = 0
    b = 0
    c = 0
    for coefficient, degree in terms:
        match degree:
            case 0:
                c = coefficient
            case 1:
                b = coefficient
            case 2:
                a = coefficient
    d = b * b - 4 * a * c
    results = []
    results.append((b * -1 - d ** 0.5) / (2 * a))
    results.append((b * -1 + d ** 0.5) / (2 * a))
    return results, d


def format_solution(terms, degree):
    degree_f = [degree0, degree1, degree2]
    if degree > 2:
        return "The polynomial degree is strictly greater than 2, I can't solve.", True
    results, d = degree_f[int(degree)](terms)
    if results is None:
        return "No solution.", False
    if results == float('inf'):
        return "Any real number is a solution.", False
    if degree == 2:
        if d > 0:
            return f"Discriminant is strictly positive, the two solutions are:\n{results[0]:6f}\n{results[1]:6f}", True
        elif d == 0:
            return f"Discriminant is zero, the solution is:\n{results[0]:6f}", True
        else:
            first_real = Fraction(results[0].real).limit_denominator(100)
            first_imag = Fraction(results[0].imag).limit_denominator(100)
            second_real = Fraction(results[1].real).limit_denominator(100)
            second_imag = Fraction(results[1].imag).limit_denominator(100)

            first_str = f"{first_real} {'+' if first_imag >= 0 else '-'} {abs(first_imag)}j"
            second_str = f"{second_real} {'+' if second_imag >= 0 else '-'} {abs(second_imag)}j"

            return f"Discriminant is strictly negative, the two complex solutions are:\n{first_str}\n{second_str}", True
    return f"The solution is:\n{results:6f}", True


def main():
    if len(sys.argv) != 2:
        print("Single string as argument")
        return
    tests = [
        {
            "input": "5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0"
        },
        {
            "input": "5 * X^0 + 4 * X^1 = 4 * X^0"
        },
        {
            "input": "8 * X^0 - 6 * X^1 + 0 * X^2 - 5.6 * X^3 = 3 * X^0"
        },
        {
            "input": "6 * X^0 = 6 * X^0"
        },
        {
            "input": "10 * X^0 = 15 * X^0"
        },
        {
            "input": "1 * X^0 + 2 * X^1 + 5 * X^2 = 0"
        }
    ]
    if sys.argv[1] != "test":
        tests = [{"input": sys.argv[1]}]
    try:
        for test in tests:
            terms = split(test['input'])
            reduced = reduce(terms)
            degree = max([s[1] for s in terms])
            solution, isDegree = format_solution(reduced, degree)
            print(test["input"])
            print(format_reduced(reduced))
            if isDegree:
                print(f"Polynomial degree: {int(degree)}")
            print(solution)
            if sys.argv[1] == "test":
                print('------------------------------')
    except:
        print("There was an error")

if __name__ == "__main__":
    main()