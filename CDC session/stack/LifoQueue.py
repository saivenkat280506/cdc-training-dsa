from queue import LifoQueue
s = LifoQueue(maxsize=5)# using queue.LifoQueue we can limit the size
s.put(10)
s.put('a')
s.put(20)
s.put('b')
s.put('c')
print(s)
print('isfull:',s.full())
print("size:",s.qsize())
print(s.get())
print(s.get())
print(s.get())
print('isempty:',s.empty())





