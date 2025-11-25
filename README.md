# My first python project
## fibonacci number
### iteration method
LOGIC:

---
def fibono(n):
  str=0;
  nxt=1
  while n>0:
    t=str+nxt
    str=nxt
    nxt=t
    n=n-1
  return t
n=int(input("Enter number: "))
print(fibono(n))

---

"![Reference_image](output.png)"

###Github link
https://github.com/MohammedHarrisN/python.git