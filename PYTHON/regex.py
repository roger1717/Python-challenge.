import re 
"""
input = "CDXXI"

regex_pattern = r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$"	# Do not delete 'r'.

print(str(bool(re.match(regex_pattern, input))))

"""


regex_pattern = r"^[789]\d{9}$" 

n = int(input())

for x in range(n):
    mobile = input().strip()
    
    if re.match(regex_pattern,mobile):
        print("YES")
    else:
        print("NO")

        break

