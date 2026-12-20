# ------------------------------------------------------------------
# -- Regular Expressions => Re Module Split And Sub --
# ------------------------------------------------------------------
# split(Pattern, String, MaxSplit)  => Return A List Of Elements Splitted On Each Match
# sub(Pattern, Replace, String, ReplaceCount) => Replace Matches With What You Want
# ------------------------------------------------------------------

import re

my_string = "Diaa Ragab El-Sayed"

search1 = re.split(r'\s', my_string)
search2 = re.split(r'\s', my_string, 1)

print(search1)
print(search2)

print('#' * 50)

string2 = "How-To_Write-A-Very_Good_Artical"

search3 = re.split("-|_", string2)

print(search3)


print("*" * 50)

# Get Words From URL

for counter, word in enumerate(search3, 1):

    if len(word) == 1:

        continue

    print(f'Word Number : {counter} => {word.lower()}')

print('^' * 50)

print(re.sub(r'\s', "_", my_string, count=2))