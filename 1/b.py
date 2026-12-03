from common import *

data = parse_data(day=1, env="prod")


ids = {}

for _id in data:
    _id = int(_id)
    if _id not in ids:
        ids[_id] = 1
    ids[_id] += 1

top_3 = [{0: MAXINT}, {0: MAXINT}, {0: MAXINT}]
for _id, n in ids.items():
    greatness = 3 - sum([v > n for top_i in top_3 for v in top_i.values()])
    top_3.insert(greatness, {_id: n})
    top_3.pop()

print(top_3)
print(mul([list(top_i.keys())[0] for top_i in top_3]))
