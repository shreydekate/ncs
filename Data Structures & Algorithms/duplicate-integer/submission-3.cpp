class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        set<int> uniqueNums;

        for (int i : nums) {
            if (uniqueNums.count(i)) 
                return true;
            else 
                uniqueNums.insert(i);
        }
        return false;
    }
};