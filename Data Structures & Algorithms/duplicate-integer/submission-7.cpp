class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        set<int> set;

        for (int n : nums) {
            if (set.count(n)) return true;
            else set.insert(n);
        }
        return false;
    }
};