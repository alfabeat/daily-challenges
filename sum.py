
"""

"""
def maxRevenue(salesRecord):
	# Write your code here
    max_revenue = []
    for row in salesRecord:
        row.sort()
        max_revenue.append(row[-1])


    return max_revenue

def main():
	#input for salesRecord
	salesRecord = []
	salesRecord_rows,salesRecord_cols  = 3, 4
	for idx in range(salesRecord_rows):
		salesRecord.append(list(map(int, input().split())))
	
	
	result = maxRevenue(salesRecord)
	print(" ".join([str(res) for res in result]))	

if __name__ == "__main__":
	main()