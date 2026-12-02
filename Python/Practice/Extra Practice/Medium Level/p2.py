n=int(input())
nums=list(map(int, input().split()))

positive_count=0
negative_count=0
even_count=0
odd_count=0

for num in nums:
    if num>0:
        positive_count+=1
    elif num<0:
        negative_count+=1
    if num % 2==0:
        even_count+=1
    else:
        odd_count+=1

print(f"Positive:{positive_count}")
print(f"Negative:{negative_count}")
print(f"Even:{even_count}")
print(f"Odd:{odd_count}")