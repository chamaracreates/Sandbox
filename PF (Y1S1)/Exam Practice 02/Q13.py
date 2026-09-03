nums = [12, 7, 25, 7, 18, 4, 7, 30]
max = nums[0]
min = nums[0]
i = 1

while i <= 7:
    if nums[i] > max:
        max = nums[i]
    if nums[i] < min:
        min = nums[i]
    i = i + 1

i = 0
count = 0

while i < len(nums):
    if nums[i] == 7:
        count = count + 1
    i = i + 1

tot = sum(nums)
avg = tot / len(nums)
nums.reverse()

print(max)
print(min)
print(count)
print(tot)
print(avg)
print(nums)