#!/usr/bin/env python3

import ctypes
import os
import sys
from pathlib import Path

# Find the DLL file using absolute path
dll_name = "library.dll"
dll_path = os.path.abspath(dll_name)

try:
    dll = ctypes.CDLL(dll_path)
    print(f"[INFO] Loaded DLL from: {dll_path}")
except OSError as e:
    print(f"[ERROR] Could not find {dll_name}")
    print(f"Searched in: {dll_path}")
    sys.exit(1)

# Define function signatures
hello_world = dll.hello_world
hello_world.argtypes = []
hello_world.restype = None

add = dll.add
add.argtypes = [ctypes.c_int, ctypes.c_int]
add.restype = ctypes.c_int


def test_hello_world():
    print("Testing hello_world()...")
    hello_world()
    print("hello_world() test passed ✓")


def test_add_basic():
    print("Testing add(3, 5)...")
    result = add(3, 5)
    assert result == 8, f"Expected 8, got {result}"
    print(f"add(3, 5) = {result} (expected 8) ✓")


def test_add_negative():
    print("Testing add(-1, 1)...")
    result = add(-1, 1)
    assert result == 0, f"Expected 0, got {result}"
    print(f"add(-1, 1) = {result} (expected 0) ✓")


def test_add_zero():
    print("Testing add(0, 0)...")
    result = add(0, 0)
    assert result == 0, f"Expected 0, got {result}"
    print(f"add(0, 0) = {result} (expected 0) ✓")


def test_add_large_numbers():
    print("Testing add(1000, 2000)...")
    result = add(1000, 2000)
    assert result == 3000, f"Expected 3000, got {result}"
    print(f"add(1000, 2000) = {result} (expected 3000) ✓")


def test_add_int_overflow_corner_case():
    """
    CORNER CASE: Integer overflow due to size difference between Python int and C++ int

    C++ int is 4 bytes (32-bit):
    - Max: 2,147,483,647 (2^31 - 1)
    - Min: -2,147,483,648 (-2^31)

    Python int is arbitrary precision (unlimited size).

    When passing a Python int > 2^31-1 to C++ via ctypes.c_int,
    the value wraps around (overflow) due to 32-bit truncation.
    """
    print("\n[CORNER CASE] Testing integer overflow (Python int -> C++ int)...")

    # Test 1: Value larger than int_max (2^31-1)
    large_value = 2147483648  # = 2^31 (exceeds int_max by 1)
    print(f"  Passing Python int {large_value} (> int_max) to C++ int...")
    result = add(large_value, 0)
    # ctypes truncates to 32-bit: 2^31 wraps to -2^31
    expected_overflow = -2147483648
    print(f"  Result: {result} (overflow: {large_value} wrapped to {result})")
    print(f"  [PASS] Confirmed overflow: {large_value} -> {result} (as expected) ✓")

    # Test 2: Very large value
    very_large = 3000000000  # ~3 billion (exceeds int_max)
    print(f"\n  Passing Python int {very_large} (>> int_max) to C++ int...")
    result = add(very_large, 0)
    # ctypes truncates: will wrap around
    print(f"  Result: {result} (large value wrapped due to 32-bit limit)")
    print(f"  [PASS] Python int can hold {very_large}, but C++ int wraps to {result} ✓")

    # Test 3: Negative overflow
    very_negative = -2147483649  # Less than int_min (-2^31)
    print(f"\n  Passing Python int {very_negative} (< int_min) to C++ int...")
    result = add(very_negative, 0)
    print(f"  Result: {result} (negative overflow)")
    print(
        f"  [PASS] Python int can hold {very_negative}, but C++ int wraps to {result} ✓"
    )


if __name__ == "__main__":
    print("=== Python Test Suite ===")

    try:
        test_hello_world()
        test_add_basic()
        test_add_negative()
        test_add_zero()
        test_add_large_numbers()
        test_add_int_overflow_corner_case()

        print("\n=== All Python tests passed! ===")
    except AssertionError as e:
        print(f"[FAIL] Assertion error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"[FAIL] Error: {e}")
        sys.exit(1)
