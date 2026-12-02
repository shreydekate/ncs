class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        vector<int> res;

        int left = 0; 
        int right = matrix[0].size();
        int top = 0;
        int bottom = matrix.size();

        while (left < right && top < bottom) {
            // completed adding top row
            for (int i = left; i < right; i++)
                res.push_back(matrix[top][i]);
            top++;

            // completed adding right column
            for (int i = top; i < bottom; i++)
                res.push_back(matrix[i][right - 1]);
            right--;

            if (!(left < right && top < bottom)) break;

            // completed adding bottom column
            for (int i = right - 1; i > left - 1; i--)
                res.push_back(matrix[bottom - 1][i]);
            bottom--;

            // completed adding left column
            for (int i = bottom - 1; i > top - 1; i--)
                res.push_back(matrix[i][left]);
            left++;
        }
        return res;
    }
};
