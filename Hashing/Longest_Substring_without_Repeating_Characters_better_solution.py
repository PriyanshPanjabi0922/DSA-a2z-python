s = "abcabcbb"

def solution(s):
    n = len(s)
    maxLen = 0
    i = 0
    hash_table = [0] * 256

    for k in range(n):
        
        val = ord(s[k])
        while hash_table[val] == 1:
            hash_table[ord(s[i])] = 0
            i+=1
            

        hash_table[val] = 1
        maxLen = max(maxLen,k - i + 1)

    return maxLen

answer = solution(s)
print(answer)