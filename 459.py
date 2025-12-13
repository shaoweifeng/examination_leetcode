'''
459. 重复的子字符串

给定一个非空的字符串 s ，检查是否可以通过由它的一个子串重复多次构成。

示例 1:

输入: s = "abab"
输出: true
解释: 可由子串 "ab" 重复两次构成。
示例 2:

输入: s = "aba"
输出: false
示例 3:

输入: s = "abcabcabcabc"
输出: true
解释: 可由子串 "abc" 重复四次构成。 (或子串 "abcabc" 重复两次构成。)
'''


class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        for i in range(0, len(s) // 2):
            t = s[0:i + 1]
            if t * (len(s) // (i + 1)) == s:
                print(t)
                return True
        return False


