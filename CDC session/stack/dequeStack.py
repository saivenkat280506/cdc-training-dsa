from collections import deque
s = deque()
s.append('a')
s.append(10)
s.append(20)
s.appendleft('b')
s.appendleft('c')
print(s)
print(s.pop())
print(s.popleft())
print(s.pop())
print(s)
s.appendleft('a')
print(s.count('a'))
s.clear()
print(s)



