n=int(input())
nums=list(map(int, input().split()))

smallest=nums[0]
largest=nums[0]

for num in nums:
    if num<smallest:
        smallest=num
    if num>largest:
        largest=num
print(smallest, largest)