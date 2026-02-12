#include <iostream>
#include <cassert>
#include <sstream>
#include <cstdlib>
#include "library.h"

void test_hello_world() {
    // Capture stdout
    std::cout << "Testing hello_world()..." << std::endl;
    hello_world();
    std::cout << "hello_world() test passed" << std::endl;
}

void test_add_basic() {
    std::cout << "Testing add(3, 5)..." << std::endl;
    int result = add(3, 5);
    assert(result == 8);
    std::cout << "add(3, 5) = " << result << " (expected 8) ✓" << std::endl;
}

void test_add_negative() {
    std::cout << "Testing add(-1, 1)..." << std::endl;
    int result = add(-1, 1);
    assert(result == 0);
    std::cout << "add(-1, 1) = " << result << " (expected 0) ✓" << std::endl;
}

void test_add_zero() {
    std::cout << "Testing add(0, 0)..." << std::endl;
    int result = add(0, 0);
    assert(result == 0);
    std::cout << "add(0, 0) = " << result << " (expected 0) ✓" << std::endl;
}

void test_add_large_numbers() {
    std::cout << "Testing add(1000, 2000)..." << std::endl;
    int result = add(1000, 2000);
    assert(result == 3000);
    std::cout << "add(1000, 2000) = " << result << " (expected 3000) ✓" << std::endl;
}

int main() {
    std::cout << "=== C++ Test Suite ===" << std::endl;
    
    try {
        test_hello_world();
        test_add_basic();
        test_add_negative();
        test_add_zero();
        test_add_large_numbers();
        
        std::cout << "\n=== All C++ tests passed! ===" << std::endl;
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "Test failed with exception: " << e.what() << std::endl;
        return 1;
    } catch (...) {
        std::cerr << "Test failed with unknown exception" << std::endl;
        return 1;
    }
}
