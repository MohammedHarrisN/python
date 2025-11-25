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

