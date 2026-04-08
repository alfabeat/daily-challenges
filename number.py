def idsOfAlumni(alumniID):
	# Write your code here

    ansID = []
    i =0
    while i < len(alumniID):
        ansID.append(alumniID[alumniID[i]-1])
        
    
        i += 1
    ansID.sort()
    if ansID[0] != alumniID[ansID[1]] or ansID[0] != alumniID[ansID[len(ansID)-1]]:
        ansID.remove(ansID[0])
    i = 1
    while i < len(ansID)-1:
        if ansID[i] != alumniID[ansID[i+1]] or ansID[i] != alumniID[ansID[i-1]]:
            ansID.remove(ansID[i])
        i += 1
    if ansID[i] != alumniID[ansID[0]] or ansID[i] != alumniID[ansID[i-1]]:
        ansID.remove(ansID[i])
    return ansID

def main():
	#input for alumniID
	alumniID = []
	alumniID_size  = 7
	alumniID = list([1,5,3,6,7,2,4])
	
	
	result = idsOfAlumni(alumniID)
	print(" ".join([str(res) for res in result]))	

if __name__ == "__main__":
	main()