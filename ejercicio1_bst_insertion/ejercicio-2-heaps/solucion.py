import heapq

def cookies(k, A):
    heapq.heapify(A)
    operaciones = 0
    while len(A) > 1 and A[0] < k:
        primera = heapq.heappop(A)
        segunda = heapq.heappop(A)
        nueva = primera + 2 * segunda
        heapq.heappush(A, nueva)
        operaciones += 1

    return operaciones if A and A[0] >= k else -1


if __name__ == "__main__":
    n, K = map(int, input().split())
    A = list(map(int, input().split()))
    print(cookies(K, A))

