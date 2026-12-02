#include <algorithm>
#include <iostream>

using Integer = long long;
using Wide = __int128_t;

constexpr Integer grid = 1024;
constexpr Integer probability_scale = grid * grid * grid;

Integer integer_power(Integer base, int exponent) {
    Integer result = 1;
    for (int index = 0; index < exponent; ++index) {
        result *= base;
    }
    return result;
}

Wide covariance_numerator(Integer x, Integer y) {
    constexpr Integer factorial[] = {1, 1, 2, 6};
    Integer joint[4][4] = {};
    Integer rows[4] = {};
    Integer columns[4] = {};
    for (int a = 0; a <= 3; ++a) {
        for (int b = a; b <= 3; ++b) {
            joint[a][b] = 6 / (factorial[a] * factorial[b - a] * factorial[3 - b])
                * integer_power(x, a) * integer_power(y - x, b - a)
                * integer_power(grid - y, 3 - b);
            rows[a] += joint[a][b];
            columns[b] += joint[a][b];
        }
    }
    Wide best = 0;
    for (int set_a = 1; set_a <= 7; ++set_a) {
        Integer a_probability = 0;
        Integer a_rows[3] = {};
        for (int a = 0; a < 3; ++a) {
            if ((set_a & (1 << a)) == 0) {
                continue;
            }
            a_probability += rows[a];
            for (int b = 0; b < 3; ++b) {
                a_rows[b] += joint[a][b];
            }
        }
        for (int set_b = 1; set_b <= 7; ++set_b) {
            Integer b_probability = 0;
            Integer joint_probability = 0;
            for (int b = 0; b < 3; ++b) {
                if (set_b & (1 << b)) {
                    b_probability += columns[b];
                    joint_probability += a_rows[b];
                }
            }
            Wide difference = Wide(joint_probability) * probability_scale
                - Wide(a_probability) * b_probability;
            Wide absolute = difference < 0 ? -difference : difference;
            best = std::max(best, 4 * absolute);
        }
    }
    return best;
}

int main() {
    Wide numerator = 0;
    for (Integer x = 0; x <= grid; ++x) {
        const Integer x_weight = x == 0 || x == grid ? 1 : 2;
        for (Integer y = x; y <= grid; ++y) {
            const Integer y_weight = y == 0 || y == grid ? 1 : 2;
            const Integer symmetry = x == y ? 1 : 2;
            numerator += x_weight * y_weight * symmetry * covariance_numerator(x, y);
        }
    }
    const Wide denominator = Wide(4) * grid * grid * probability_scale * probability_scale;
    std::cout.precision(15);
    std::cout << "Trapezoid sum " << static_cast<long double>(numerator) / denominator << '\n';
    if (100000 * numerator >= 34828 * denominator) {
        return 1;
    }
    std::cout << "Exact rational comparison passed: sum < 0.34828\n";
}
