class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.length() != t.length()) {
            return false;
        }

        unordered_map<char, int> map1;
        unordered_map<char, int> map2;
        
        for (char c : s) {
            map1[c]++;
        }
        
        for (char d : t) {
            map2[d]++;
        }

        return map1 == map2;
    }
};
