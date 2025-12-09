import sys

def char_group(c: str) -> int:
    if '0' <= c <= '9':
        return 0      
    if 'A' <= c <= 'Z':
        return 1     
    return 2          

def code_key(s: str):
    return tuple((char_group(c), ord(c)) for c in s)

data = sys.stdin.read().strip().split()
if not data:
    sys.exit(0)

it = iter(data)
n = int(next(it))

items = []
for _ in range(n):
    p = int(next(it))
    city = next(it)
    code = next(it)
    t = int(next(it))
    items.append((p, city, code, t))

items.sort(key=lambda x: (
    x[0],              
    x[1].lower(),      
    code_key(x[2]),    
    x[3]               
))

out_lines = []
for p, city, code, t in items:
    out_lines.append(f"{p} {city} {code} {t}")

sys.stdout.write("\n".join(out_lines))

