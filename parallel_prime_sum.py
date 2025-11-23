import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def simple_prime_sum(limit):
    return sum(n for n in range(2, limit + 1) if is_prime(n))

if __name__ == '__main__':
    limit = 100000
    print(f"Calculating sum of primes up to {limit}...")
    total = simple_prime_sum(limit)
    print(f"Total sum of all primes up to {limit}: {total}")