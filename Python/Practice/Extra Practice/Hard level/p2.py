n=int(input())
nums=list(map(int, input().split()))
processed_count = 0
for num in nums:
    if num % 2 == 0:
        continue 
    temp=num
    digit_sum=0
    while temp>0:
        digit_sum+=temp%10
        temp //= 10
        
    if digit_sum > 20:
        break     
    print(f"{num} {digit_sum}")
    processed_count += 1
print(processed_count)