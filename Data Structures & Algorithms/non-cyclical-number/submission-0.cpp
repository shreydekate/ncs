class Solution {
public:
    bool isHappy(int n) {
        string num = to_string(n);
        unordered_set<int> set;

        while (!set.count(n)) {
            set.insert(n);
            n = sumOfSquares(n);

            if (n == 1) return true;
        }
        return false;
    }
    int sumOfSquares(int n) {
        int res = 0;

        while (n != 0) {
            int digit = n%10;
            digit = pow(digit, 2);
            res += digit;
            n = n/10;
        }
        return res;
    }
};
