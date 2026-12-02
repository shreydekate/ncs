class Solution {
public:
    void setZeroes(vector<vector<int>>& matrix) {
        vector<vector<int>> coords;

        for (int i = 0; i < matrix.size(); i++) {
            for (int j = 0; j < matrix[i].size(); j++) {
                if (matrix[i][j] == 0)
                    coords.push_back({i, j});
            }
        }

        for (int i = 0; i < coords.size(); i++) {
            for (int j = 0; j < matrix[coords[i][0]].size(); j++)
                matrix[coords[i][0]][j] = 0;
        }

        for (int i = 0; i < coords.size(); i++) {
            for (int j = 0; j < matrix.size(); j++)
                matrix[j][coords[i][1]] = 0;
        }
    }
};

// [[2, 3, 0],
//  [3, 0, 1],
//  [1, 2, 0],
//  [1, 2, 3]]

// [[0, 0, 0],
//  [0, 0, 0],
//  [0, 0, 0],
//  [1, 0, 0]]