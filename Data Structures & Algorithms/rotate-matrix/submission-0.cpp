class Solution {
public:
    void rotate(vector<vector<int>>& matrix) {
        int left = 0;
        int right = matrix.size() - 1;

        while (left < right) {
            for (int i = 0; i < right-left; i++) {
                int top = left;
                int bottom = right;
                // saving top left elem
                int topLeft = matrix[top][left + i];
                // moving bottom left into top left
                matrix[top][left + i] = matrix[bottom - i][left];
                // moving bottom right into bottom left
                matrix[bottom - i][left] = matrix[bottom][right - i];
                // moving top right into bottom right
                matrix[bottom][right - i] = matrix[top + i][right];
                // moving top left into top right
                matrix[top + i][right] = topLeft;
            }
            right--;
            left++;
        }
    }
};
