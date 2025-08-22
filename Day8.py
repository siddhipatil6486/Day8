def reverseWords(s: str) -> str:
    n = len(s)
    words = []
    i = 0

    while i < n and s[i] == ' ':
        i += 1

    
    while i < n:
        # collect characters of a word
        word = []
        while i < n and s[i] != ' ':
            word.append(s[i])
            i += 1
        if word:
            words.append("".join(word))
        
        
        while i < n and s[i] == ' ':
            i += 1

    
    left, right = 0, len(words) - 1
    while left < right:
        words[left], words[right] = words[right], words[left]
        left += 1
        right -= 1

    
    return " ".join(words)


# Test cases
print(reverseWords("the sky is blue"))     
print(reverseWords("  hello world  "))     
print(reverseWords("a good   example"))    
print(reverseWords("    "))                
print(reverseWords("word"))                 
