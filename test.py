import sys
# import numpy as np
# import pandas as pd
# from sklearn import ...
def decode(trans, lines):
    ans = ""
    while len(trans) > 0:
        for line in lines:        
            if trans.startswith(" "):
                ans += " "
                trans = trans[1:]
                
            elif trans.startswith(line.partition("|")[0]):
                ans += line.partition("|")[2]
                trans = trans[len(line.partition("|")[0]):]
                
    return ans
trans =""
lines = []

for line in sys.stdin:
    if trans == "":
        trans = line.strip()
    else:
        lines.append(line.strip())
print(decode(trans, lines))
    

"5748494348 574159 544845 57494E44 424C4F5753"