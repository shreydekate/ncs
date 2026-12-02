class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        // we know that only letters a-z (inclusive) exist (26 letters total)
        unordered_map<string, vector<string>> res;

        for (const auto& s : strs) {
            vector<int> count (26, 0); // setting count array to length 26, prefilled w/ 0
            for (char c : s) 
                count[c - 'a']++; // subtracting ascii val of char c from 'a' - idx = [0, 25]

            // creating key for hashmap
            string key = to_string(count[0]);
            for (int i = 1; i < 26; ++i)
                key += ',' + to_string(count[i]);
            
            res[key].push_back(s);
        }

        vector<vector<string>> result;
        for (const auto& pair : res)
            result.push_back(pair.second);
        
        return result;
    } 
};
