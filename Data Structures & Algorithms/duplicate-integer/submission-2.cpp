class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        set<int> dupes;

        for (int num : nums) {
            if (dupes.count(num) > 0) {
                return true;
            }
            dupes.insert(num);
        }
        return false;
    }
};