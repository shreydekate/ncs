from functools import cache

'''

You are given an integer n representing the number of steps to reach the top of a staircase.

You can climb with either 1 or 2 steps at a time.

Return the number of distinct ways to climb to the top of the staircase.

target: n, find ways to reach n by climbing 1 or 2 steps. looking for distinct ways to do so.

Example:

Input: n = 2

Output: 2

1, 2 --> 

we start at 0
 - climb 1 step -> is 0 + 1 < 2? 
    - if yes, then we can climb 1 or 2 steps
    - if no, then we stop and return

 - climb 2 steps -> is 0 + 2 < 2?
    - if yes, then we can climb 1 or 2 steps
    - if no, then we stop and return


target = n

we start at curr_amt:
 - climb 1 step -> is curr_amt + 1 < target? 
    - if yes, then we can climb 1 or 2 steps
    - if no, then we stop and return

 - climb 2 steps -> is curr_amt + 2 < target?
    - if yes, then we can climb 1 or 2 steps
    - if no, then we stop and return

this reminds of a recurrence relation

constant space (O(1)) solution:

we start at 0:
 - climb up 1 step -> is 0 + 1 <= n?
    - if yes, then we can climb up 1 or 2 steps
    - if no, then we stop and return

 - climb up 2 steps -> is 0 + 2 <= n ?
    - if yes, then we can climb up 1 or 2 steps
    - if no, then we stop and return

@cache decorator in python

time complexity: 

possible states: O(1)

cc: n * O(1) = O(n)


'''


class Solution:
    def climbStairs(self, n: int) -> int:
        @cache
        def climbUp(i):
            if i + 1 > n:
                return 1
            if i + 2 > n:
                return 1
            
            return climbUp(i + 1) + climbUp(i + 2)
        
        return climbUp(0)








