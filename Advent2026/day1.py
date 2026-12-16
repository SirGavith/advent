
nums = []
with open("data/input.txt", "r", encoding="utf-8") as file:
    for line in file:
        nums.append(int(line.strip()))

freqs: dict[int,int] = {}

for num in nums:
    if num in freqs:
        freqs[num] += 1
    else: freqs[num] = 1

print(freqs)

s = sorted(freqs.items(), key=lambda item: item[1], reverse=False)

p = 1

for a in s[:3]:
    p *= a[0]

print(p)
