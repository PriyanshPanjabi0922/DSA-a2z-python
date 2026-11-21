s = "abcabcbb"

def solution(s):
    n = len(s)
    maxLen = 0

    for i in range(n):
        hash_table = [0] * 256
        for j in range(i,n):
            val = ord(s[j])
            if hash_table[val] == 1:
                break

            hash_table[val] = 1
            current_lan = j - i + 1
            maxLen = max(maxLen,current_lan)

    return maxLen

answer = solution(s)
print(answer)