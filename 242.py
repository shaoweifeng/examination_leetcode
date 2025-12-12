'''
242. 有效的字母异位词
给定两个字符串 s 和 t ，编写一个函数来判断 t 是否是 s 的 字母异位词。



示例 1:

输入: s = "anagram", t = "nagaram"
输出: true
示例 2:

输入: s = "rat", t = "car"
输出: false
'''
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        m = dict()
        if len(s) != len(t):
            return False
        for i in range(0, len(s)):
            m[s[i]] = m.get(s[i] ,0) +1
            m[t[i]] = m.get(t[i], 0) - 1
        for ch in m:
            # 如果是true 则输出False
            # 如果全是False，则输出True
            if m[ch]:
                return False
        return True



