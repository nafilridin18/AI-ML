n=int(input())
nums=list(map(int, input().split()))
found = False
for num in nums:
    if num>100:
        print(num)
        found=True
        break 
if not found:
    print("Not Found")