def mix(s1, s2):
    s1 = s1.lower().replace(" ", "")
    s2 = s2.lower().replace(" ", "")
    one = ''
 
    for char in s1:
        
        if s1.count(char) > 1 and s2.count(char) > 1:
            if s1.count(char) > s2.count(char):
                one += "1:"
                i=0        
                while i < s1.count(char):
                    one += char
                    i += 1
                one += '/'
         
            elif s2.count(char) > s1.count(char):
                one += "2:"
                i=0        
                while i < s2.count(char):
                    one += char
                    i += 1
                one += '/'
           
            else:
                one += "=:"
                i=0        
                while i < s1.count(char):
                    one += char
                    i += 1
                one += '/'
      
            s1= s1.replace(char, "")
            s2= s2.replace(char, "")
    for char in s2:
        if s2.count(char) > 1:
            one += "2:"
            i=0        
            while i < s2.count(char):
                one += char
                i += 1
            one += '/'
            s2= s2.replace(char, "")
    return one[:-1] 

print(mix("Are they here", "yes, they are here"))
print(mix("Sadus:cpms>orqn3zecwGvnznSgacs","MynwdKizfd$lvse+gnbaGydxyXzayp"))
print(mix("looping is fun but dangerous", "less dangerous than coding"))
print(mix(" In many languages", " there's a pair of functions"))
print(mix("Lords of the Fallen", "gamekult"))
print(mix("codewars", "codewars"))
print(mix("A generation must confront the looming ", "codewarrs"))