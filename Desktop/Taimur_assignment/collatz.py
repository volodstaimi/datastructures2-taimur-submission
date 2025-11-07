def collatz(n):
    if n == 1:
        print(f"{n}")
        return 1
    
    print(f"{n} -> ", end="")
    
    if n % 2 == 0:
        return collatz(n // 2)
    else:
        return collatz(3 * n + 1)


def collatz_with_steps(n):
    def collatz_helper(n, steps):
        if n == 1:
            return steps
        
        if n % 2 == 0:
            return collatz_helper(n // 2, steps + 1)
        else:
            return collatz_helper(3 * n + 1, steps + 1)
    
    return collatz_helper(n, 0)


def collatz_sequence(n):
    if n == 1:
        return [1]
    
    if n % 2 == 0:
        return [n] + collatz_sequence(n // 2)
    else:
        return [n] + collatz_sequence(3 * n + 1)


def test_collatz():
    print("=" * 50)
    print("Collatz Conjecture Tests")
    print("=" * 50)
    
    test_values = [7, 10, 15, 27, 100]
    
    for n in test_values:
        print(f"\nStarting with n = {n}:")
        print("Sequence: ", end="")
        collatz(n)
        
        sequence = collatz_sequence(n)
        steps = collatz_with_steps(n)
        
        print(f"Full sequence: {sequence}")
        print(f"Number of steps to reach 1: {steps}")
        print("-" * 30)
    
    print("\nEdge Cases:")
    print("n = 1: ", end="")
    collatz(1)
    
    print("\nLarge number test:")
    print("n = 1000: Steps to reach 1 =", collatz_with_steps(1000))
    
    print("\n" + "=" * 50)
    print("Mathematical Formula:")
    print("f(x) = { x/2     if x is even")
    print("       { 3x + 1  if x is odd")
    print("=" * 50)


if __name__ == "__main__":
    test_collatz()
