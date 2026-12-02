/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    TreeNode* invertTree(TreeNode* root) {
        // base case: there's no root
        if (!root) return nullptr;

        // swapping the children
        swap(root->left, root->right); // built-in c++ stl function to swap two vars vals
        invertTree(root->left);
        invertTree(root->right);

        return root;
    }
};
