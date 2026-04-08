time =0
def mix(num, rot): 
    global time
    neednum=0
    if rot[0]==("L"):
        neednum= int(rot.strip("L"))
        while num - (neednum) <0:
            neednum -= 100
            time +=1
        
        num -= (neednum)
    #    if num ==0:
           
     #       time +=1
        return num
    else:
        neednum= int(rot.strip("R"))
        while num + (neednum) > 99:
            neednum = (neednum) - 100
            time +=1
        num += (neednum)
        #if num ==0:
         #   time +=1
        return num
            
    

file= open('pass.txt','r')
x=50

for i in file:
    
    x= (mix(x, i))
print(time)