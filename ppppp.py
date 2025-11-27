from collections import deque
def modifyQueue(q, k):
    stack = [] 
    for _ in range(k):
        stack.append(q.popleft())
    while stack:
        q.appendleft(stack.pop())  
    q.rotate(-k) 
    return q
if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    N = int(data[0])
    K = int(data[1])
    q = deque(map(int, data[2:2+N]))
    result = modifyQueue(q, K)
    print(' '.join(map(str, result)))