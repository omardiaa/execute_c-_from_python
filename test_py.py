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


if __name__ == "__main__":
    print("=== Python Test Suite ===")

    try:
        test_hello_world()
        test_add_basic()
        test_add_negative()
        test_add_zero()
        test_add_large_numbers()

        print("\n=== All Python tests passed! ===")
    except AssertionError as e:
        print(f"[FAIL] Assertion error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"[FAIL] Error: {e}")
        sys.exit(1)
