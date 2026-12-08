import random
from collections import Counter


def assign_questions(n, p, k, seed=None):
    """Assign k distinct questions (from a pool of n) to each of p students.

    Each student gets the k least-used questions so far (ties broken randomly),
    so no student gets duplicates and question usage counts differ by at most 1.
    """
    if k > n:
        raise ValueError("k cannot exceed the pool size n")
    rng = random.Random(seed)
    counts = [0] * n
    assignments = []
    for _ in range(p):
        order = list(range(n))
        rng.shuffle(order)
        order.sort(key=lambda q: counts[q])  # stable: random tie-breaking
        chosen = order[:k]
        for q in chosen:
            counts[q] += 1
        assignments.append(sorted(chosen))
    return assignments


if __name__ == "__main__":
    n, p, k = 20, 15, 5
    result = assign_questions(n, p, k)
    for i, qs in enumerate(result, 1):
        print(f"Student {i:2d}: {[q + 1 for q in qs]}")
    usage = Counter(q for qs in result for q in qs)
    print("\nTimes each question is used:")
    print({q + 1: usage[q] for q in range(n)})
