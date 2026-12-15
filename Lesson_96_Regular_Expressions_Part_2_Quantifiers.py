# -------------------------------------------------
# Lesson 96: Regular Expressions - Quantifiers
# -------------------------------------------------
# *     => 0 or more
# +     => 1 or more
# ?     => 0 or 1
# {3}   => Exactly 3
# {2,4} => Between 2 and 4
# {2,}  => 2 or more
# -------------------------------------------------

import re

text = "My numbers are 010-1234 and 011-56789"
pattern = r"\d{3}-\d{4}"

print(re.findall(pattern, text))