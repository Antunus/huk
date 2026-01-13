def AND(a, b):
    """Bitwise AND operation"""
    return a & b

def OR(a, b):
    """Bitwise OR operation"""
    return a | b

def NOT(a):
    """Bitwise NOT operation (returns 1 if input is 0, else 0)"""
    return 1 if a == 0 else 0

def NAND(a, b):
    """NOT-AND operation"""
    return NOT(AND(a, b))

def NOR(a, b):
    """NOT-OR operation"""
    return NOT(OR(a, b))

def XOR(a, b):
    """Exclusive OR operation"""
    return a ^ b

def XNOR(a, b):
    """Exclusive NOR operation"""
    return NOT(XOR(a, b))

def print_truth_table(gate_name, gate_func, inputs=2):
    """Print truth table for a logic gate"""
    print(f"\n{gate_name} Gate Truth Table:")
    print("-" * 30)
    
    if inputs == 1:
        print("A | Output")
        print("--|-------")
        for a in [0, 1]:
            result = gate_func(a)
            print(f"{a} |   {result}")
    else:
        print("A | B | Output")
        print("--|---|-------")
        for a in [0, 1]:
            for b in [0, 1]:
                result = gate_func(a, b)
                print(f"{a} | {b} |   {result}")

# Demonstrate all logic gates
if __name__ == "__main__":
    print("=" * 40)
    print("LOGIC GATES IMPLEMENTATION")
    print("=" * 40)
    
    # Two-input gates
    print_truth_table("AND", AND)
    print_truth_table("OR", OR)
    print_truth_table("NAND", NAND)
    print_truth_table("NOR", NOR)
    print_truth_table("XOR", XOR)
    print_truth_table("XNOR", XNOR)
    
    # One-input gate
    print_truth_table("NOT", NOT, inputs=1)
    
    # Example usage
    print("\n" + "=" * 40)
    print("EXAMPLE USAGE:")
    print("=" * 40)
    a, b = 1, 0
    print(f"\nInput: A={a}, B={b}")
    print(f"AND({a}, {b}) = {AND(a, b)}")
    print(f"OR({a}, {b}) = {OR(a, b)}")
    print(f"XOR({a}, {b}) = {XOR(a, b)}")
    print(f"NAND({a}, {b}) = {NAND(a, b)}")
    print(f"NOR({a}, {b}) = {NOR(a, b)}")
    print(f"XNOR({a}, {b}) = {XNOR(a, b)}")
    print(f"NOT({a}) = {NOT(a)}")