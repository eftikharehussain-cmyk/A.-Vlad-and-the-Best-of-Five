# A.-Vlad-and-the-Best-of-Five
t = int(input())
for _ in range(t):
	s = input().strip()
	count = 0
	count1 = 0
	for i in s:
		if i == "A":
			count += 1
		else:
			count1 += 1
	_max = max(count, count1)
	if _max == count:
		print("A")
	else:
		print("B")
