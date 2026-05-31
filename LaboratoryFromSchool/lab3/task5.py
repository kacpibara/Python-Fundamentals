STR = "ACTG"

# p1_STR = "ATCGATCGATCGATCG"
# p2_STR = "ATCGATCGATCGATCG"
# min_pattern = 3

p1_STR = "GCGCGCGC"
p2_STR = "GCGCGCGCGCGC"
min_pattern = 6

def find_STR(p1_STR, p2_STR, min_pattern):
    for i in range(len(p1_STR)):
        for j in range(i+1, len(p1_STR)+ 1):
            print(i)

print(find_STR(p1_STR, p2_STR, min_pattern))