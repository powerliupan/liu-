def contains_palindrome(s):
    n = len(s)
    for i in range(n):
        for j in range(i + 2, n + 1):  # 子串长度至少为2
            substr = s[i:j]
            if substr == substr[::-1]:
                return True
    return False

# 示例
print(contains_palindrome("abcba"))  # True
print(contains_palindrome("abcdef")) # False