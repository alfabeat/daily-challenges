def strip_comments(strng, markers):
    temp = ''
    result = []
    result = strng.split('\n')
    for i in range(len(result)):
        for j in markers:
            if j in result[i]:
                temp = result[i].index(j)
                result[i] = result[i][:temp].rstrip()
            
      
    return '\n'.join(result) 

print(strip_comments('apples, pears # and bananas\ngrapes\nbananas !apples', ['#', '!']), )
print(strip_comments('a #b\nc\nd $e f g', ['#', '$']),)
