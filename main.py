# 6
def top_two_words(text):
    words = text.lower().split()
    uniq = list(set(words))
    uniq.sort(key=lambda w: words.count(w), reverse=True)
    return uniq[:2]

# 7
def format_reverse_three(s):
    rev = s[::-1]
    return "-".join(rev[i:i+3] for i in range(0, len(rev), 3))

# 8
def merge_keep_order(a, b):
    result = []
    for x in a + b:
        if x not in result:
            result.append(x)
    return result

# 9
def index_value_pairs(lst):
    return [(i, lst[i]) for i in range(len(lst))]

# 10
def consecutive_sum_groups(lst):
    res = []
    total = lst[0]
    for i in range(1, len(lst)):
        if lst[i] == lst[i-1]:
            total += lst[i]
        else:
            res.append(total)
            total = lst[i]
    res.append(total)
    return res
