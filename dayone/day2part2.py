from collections import Counter
import math

file = open('input', 'r')
least = Counter(file).most_common()[-3:]
result = []

for x in least:
    print(x)
    res = str(x).replace("('", "")[:-7]
    result.append(int(res))

print(math.prod(result))
