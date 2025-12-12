def generate_parentheses(n):
    """
    Generate all combinations of well-formed parentheses for n pairs.
    
    This function uses a recursive backtracking approach. The key idea is to
    build valid strings incrementally, keeping track of how many opening and
    closing parentheses we've used.
    
    Args:
        n (int): Number of pairs of parentheses to generate.
        
    Returns:
        list: A list of strings containing all valid combinations.
    """
    # Store all valid combinations
    results = []
    
    def backtrack(current_string, open_count, close_count):
        """
        Recursive helper function to build valid parentheses combinations.
        
        The backtracking works by exploring all valid choices at each step:
        1. Add an opening parenthesis if we haven't used all n open parentheses
        2. Add a closing parenthesis if we have more open than close parentheses
        
        Args:
            current_string (str): The string being built in the current recursion path
            open_count (int): Number of opening parentheses used so far
            close_count (int): Number of closing parentheses used so far
        """
        # Base case: we've used all n pairs (total length = 2 * n)
        if len(current_string) == 2 * n:
            results.append(current_string)
            return
        
        # Decision 1: Add an opening parenthesis '('
        # We can add an opening parenthesis if we haven't used all n open parentheses
        if open_count < n:
            # Make the choice: add '('
            backtrack(current_string + '(', open_count + 1, close_count)
            # After returning from recursion, we implicitly backtrack
            # (no explicit undo needed because we pass a new string)
        
        # Decision 2: Add a closing parenthesis ')'
        # We can add a closing parenthesis only if we have more open than close parentheses
        # This ensures we never have an invalid string like "())" where closing
        # parentheses outnumber opening ones
        if close_count < open_count:
            # Make the choice: add ')'
            backtrack(current_string + ')', open_count, close_count + 1)
            # Again, implicit backtracking occurs when recursion returns
    
    # Start the backtracking process with empty string and zero counts
    backtrack("", 0, 0)
    return results


def generate_parentheses_iterative(n):
    """
    Alternative iterative solution using dynamic programming.
    
    This approach builds solutions from smaller to larger n:
    For any valid parentheses string, it can be written as (a)b where:
    - a and b are valid parentheses strings (possibly empty)
    - a has i pairs, b has n-1-i pairs for some i
    
    Time complexity: O(4^n / sqrt(n)) (Catalan numbers)
    Space complexity: O(4^n / sqrt(n)) for storing results
    """
    if n == 0:
        return [""]
    
    # dp[i] stores all valid parentheses strings with i pairs
    dp = [[] for _ in range(n + 1)]
    dp[0] = [""]  # Base case: 0 pairs = empty string
    
    # Build solutions for k = 1 to n
    for k in range(1, n + 1):
        # For each valid parentheses string with k pairs, it can be (a)b
        # where a has i pairs and b has k-1-i pairs
        for i in range(k):
            # All strings from dp[i] can be 'a'
            for a in dp[i]:
                # All strings from dp[k - 1 - i] can be 'b'
                for b in dp[k - 1 - i]:
                    dp[k].append('(' + a + ')' + b)
    
    return dp[n]


def generate_parentheses_with_stack(n):
    """
    Alternative implementation that explicitly shows the backtracking stack.
    
    This version maintains a stack of decisions to make the backtracking
    process more explicit and easier to visualize.
    """
    results = []
    stack = [('', 0, 0)]  # Each element: (current_string, open_count, close_count)
    
    while stack:
        current, open_count, close_count = stack.pop()
        
        # Check if we have a complete valid string
        if len(current) == 2 * n:
            results.append(current)
            continue
        
        # Try adding closing parenthesis first (using stack LIFO order,
        # we'll process opening parentheses first for DFS-like exploration)
        if close_count < open_count:
            stack.append((current + ')', open_count, close_count + 1))
        
        # Try adding opening parenthesis
        if open_count < n:
            stack.append((current + '(', open_count + 1, close_count))
    
    return results


def is_valid_parentheses(s):
    """
    Helper function to validate if a string contains well-formed parentheses.
    
    Args:
        s (str): String to validate
        
    Returns:
        bool: True if s is valid, False otherwise
    """
    balance = 0
    for char in s:
        if char == '(':
            balance += 1
        else:  # char == ')'
            balance -= 1
            # If balance goes negative at any point, it's invalid
            if balance < 0:
                return False
    return balance == 0


def test_generate_parentheses():
    """Test function to verify the implementation."""
    test_cases = [
        (0, [""]),
        (1, ["()"]),
        (2, ["(())", "()()"]),
        (3, ["((()))", "(()())", "(())()", "()(())", "()()()"]),
    ]
    
    print("Testing generate_parentheses:")
    print("-" * 50)
    
    for n, expected in test_cases:
        result = generate_parentheses(n)
        result.sort()
        expected.sort()
        
        # Validate each generated string
        all_valid = all(is_valid_parentheses(s) for s in result)
        
        if result == expected and all_valid:
            print(f"n={n}: PASS ({len(result)} combinations)")
        else:
            print(f"n={n}: FAIL")
            print(f"  Expected: {expected}")
            print(f"  Got: {result}")
            print(f"  All valid: {all_valid}")
    
    # Additional test: verify count matches Catalan number
    print("\nVerifying counts match Catalan numbers:")
    for n in range(1, 6):
        result = generate_parentheses(n)
        catalan = [1, 1, 2, 5, 14, 42]  # C0 to C5
        if len(result) == catalan[n]:
            print(f"n={n}: {len(result)} combinations ✓ (Catalan C{n} = {catalan[n]})")
        else:
            print(f"n={n}: ERROR - Expected {catalan[n]}, got {len(result)}")


def explain_algorithm(n=3):
    """
    Print a detailed explanation of how the algorithm works for a given n.
    """
    print("ALGORITHM EXPLANATION")
    print("=" * 60)
    print(f"Generating all well-formed parentheses for n = {n}")
    print()
    print("KEY CONSTRAINTS:")
    print("1. We can add '(' if open_count < n")
    print("2. We can add ')' if close_count < open_count")
    print("3. We're done when string length = 2 * n")
    print()
    print("DECISION TREE (partial):")
    print()
    
    # Simple recursive function to print decision tree
    def print_tree(current, open_count, close_count, depth, max_depth=3):
        if depth > max_depth:
            return
        
        indent = "  " * depth
        print(f"{indent}current='{current}', open={open_count}, close={close_count}")
        
        # Show possible next moves
        if open_count < n and depth < max_depth:
            print(f"{indent}  → Add '('")
            print_tree(current + '(', open_count + 1, close_count, depth + 1, max_depth)
        
        if close_count < open_count and depth < max_depth:
            print(f"{indent}  → Add ')'")
            print_tree(current + ')', open_count, close_count + 1, depth + 1, max_depth)
    
    print_tree("", 0, 0, 0, max_depth=3)
    
    print()
    print("COMPLETE RESULTS:")
    results = generate_parentheses(n)
    for i, s in enumerate(results, 1):
        print(f"{i:2}. {s} (valid: {is_valid_parentheses(s)})")


# Main execution
if __name__ == "__main__":
    # Example usage
    n = 3
    print(f"Generating parentheses for n = {n}")
    print("-" * 40)
    
    # Method 1: Recursive backtracking (recommended)
    result = generate_parentheses(n)
    print("Recursive backtracking result:")
    print(result)
    print()
    
    # Verify all are valid
    print("Verifying all strings are valid:")
    for s in result:
        print(f"  '{s}': {is_valid_parentheses(s)}")
    print()
    
    # Show iterative result (should be same)
    iterative_result = generate_parentheses_iterative(n)
    iterative_result.sort()
    result.sort()
    print(f"Results match between recursive and iterative: {result == iterative_result}")
    print()
    
    # Run tests
    test_generate_parentheses()
    print()
    
    # Detailed explanation
    explain_algorithm(n)