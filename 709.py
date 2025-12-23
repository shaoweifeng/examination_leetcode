'''
709. 转换成小写字母

提示
给你一个字符串 s ，将该字符串中的大写字母转换成相同的小写字母，返回新的字符串。


示例 1：

输入：s = "Hello"
输出："hello"
示例 2：

输入：s = "here"
输出："here"
示例 3：

输入：s = "LOVELY"
输出："lovely"
'''

class Solution:
    def toLowerCase(self, s: str) -> str:
        s2=''
        #a-z 的编号（十进制）是从 97 到 122
        for i in range(0,len(s)):
            if ord(s[i]) <= 90 and ord(s[i]) >= 65:
                s2=s2+chr(ord(s[i])+32)
                continue
            s2=s2 + s[i]
        return s2
