# C++ to Python Integration via DLL / ctypes

A minimal implementation demonstrating **Foreign Function Interface (FFI)** between C++ and Python using Windows DLLs and Python's `ctypes` library.

## 📋 Overview

This project demonstrates the core concept: **use Python as the glue layer** while **leveraging C++ for performance-critical logic**.

### Key Features

- ✅ C++ shared library (`.dll`) compiled with static linking
- ✅ No external dependencies
- ✅ Python (`ctypes`) integration
- ✅ TDD approach: tests written before implementation
- ✅ Both C++ unit tests and Python integration tests

---

## 🏗️ Project Structure

```
.
├── library.h             # Public header with extern "C" declarations
├── library.cpp           # Implementation (hello_world, add)
├── test_cpp.cpp          # C++ test suite
├── test_py.py            # Python test suite (ctypes integration)
├── build.ps1             # Build script (compile + test)
├── CMakeLists.txt        # CMake configuration (reference only)
└── README.md             # This file
```

### Output Files (Generated)

```
├── library.dll           # Compiled shared library
├── test_cpp.exe          # C++ test executable
```

---

## 🛠️ How to Build

### Prerequisites

- **Windows** with MinGW g++ installed
- **Python 3** (for running Python tests)

### Build & Test (All-in-One)

```powershell
powershell -ExecutionPolicy Bypass -File .\build.ps1
```

This script will:
1. Compile `library.cpp` → `library.dll`
2. Compile `test_cpp.cpp` → `test_cpp.exe` (linked against `library.dll`)
3. Run C++ tests
4. Run Python tests
5. Report success/failure

### Manual Compilation

**Build the DLL:**
```powershell
g++ -shared -static -DBUILDING_LIBRARY -o library.dll library.cpp
```

**Build C++ tests:**
```powershell
g++ -o test_cpp.exe test_cpp.cpp -L. -llibrary
```

**Run C++ tests:**
```powershell
.\test_cpp.exe
```

**Run Python tests:**
```powershell
python test_py.py
```

---

## 📚 Exported Functions

### `void hello_world(void)`

Prints "Hello World!" to stdout. Used to verify library loading and execution.

**C++ Call:**
```cpp
hello_world();
```

**Python Call:**
```python
dll.hello_world()
```

**Output:**
```
Hello World!
```

---

### `int add(int a, int b)`

Returns the sum of two integers. Tests basic parameter passing and return value.

**C++ Call:**
```cpp
int result = add(3, 5);  // result = 8
```

**Python Call:**
```python
result = dll.add(3, 5)   # result = 8
```

---

## 🐍 Python Integration (ctypes)

### Loading the DLL

```python
import ctypes
import os

dll_path = os.path.abspath("library.dll")
dll = ctypes.CDLL(dll_path)
```

### Defining Function Signatures

Before calling, declare argument and return types:

```python
# void hello_world(void)
hello_world = dll.hello_world
hello_world.argtypes = []
hello_world.restype = None

# int add(int a, int b)
add = dll.add
add.argtypes = [ctypes.c_int, ctypes.c_int]
add.restype = ctypes.c_int
```

### Calling Functions

```python
# Call hello_world
hello_world()

# Call add
result = add(3, 5)
print(f"3 + 5 = {result}")  # 3 + 5 = 8
```

---

## ✅ Test Suites

### C++ Tests (test_cpp.cpp)

Tests the library functions directly by linking against `library.dll`:

- `test_hello_world()` — Verifies execution without crashing
- `test_add_basic()` — Verify `add(3, 5) == 8`
- `test_add_negative()` — Verify `add(-1, 1) == 0`
- `test_add_zero()` — Verify `add(0, 0) == 0`
- `test_add_large_numbers()` — Verify `add(1000, 2000) == 3000`

**Run:**
```powershell
.\test_cpp.exe
```

---

### Python Tests (test_py.py)

Tests the FFI integration using ctypes to load and call the DLL:

- `test_hello_world()` — Verify DLL is loaded and function executes
- `test_add_basic()` — Verify `add(3, 5) == 8`
- `test_add_negative()` — Verify `add(-1, 1) == 0`
- `test_add_zero()` — Verify `add(0, 0) == 0`
- `test_add_large_numbers()` — Verify `add(1000, 2000) == 3000`

**Run:**
```powershell
python test_py.py
```

---

## 📦 Technical Details

### Symbol Visibility (extern "C")

The header uses `extern "C"` to prevent C++ name mangling, allowing C-compatible function names:

```cpp
#ifdef __cplusplus
extern "C" {
#endif

LIBRARY_API void hello_world(void);
LIBRARY_API int add(int a, int b);

#ifdef __cplusplus
}
#endif
```

This ensures function symbols in the DLL match the names used in ctypes.

### Windows DLL Export Macro

The `LIBRARY_API` macro handles DLL export/import declarations:

```cpp
#ifdef _WIN32
  #ifdef BUILDING_LIBRARY
    #define LIBRARY_API __declspec(dllexport)  // When building DLL
  #else
    #define LIBRARY_API __declspec(dllimport)  // When using DLL
  #endif
#endif
```

### Static Linking

The DLL is compiled with `-static` to embed C++ runtime libraries, eliminating external dependencies:

```powershell
g++ -shared -static -DBUILDING_LIBRARY -o library.dll library.cpp
```

This ensures the DLL works on any Windows system without requiring MinGW runtime files.

## 🎯 Homework Requirements Met

| Requirement | Status | Details |
|-------------|--------|---------|
| **Core Concept** | ✅ | Python as glue, C++ for performance |
| **FFI Strategy** | ✅ | Shared Object (`.dll`), `extern "C"`, ctypes |
| **Symbol Visibility** | ✅ | Header with `extern "C"` and `LIBRARY_API` |
| **Part 1 — DLL** | ✅ | `library.dll` with `hello_world()` and `add()` |
| **Part 2 — Python FFI** | ✅ | Python loads `.dll` via ctypes, calls functions |
| **TDD Approach** | ✅ | Tests written (failing), then implementation |
| **Clean Build** | ✅ | Single `build.ps1` script compiles and tests |

---

## ⚡ Quick Start

```powershell
# 1. Build everything and run all tests
powershell -ExecutionPolicy Bypass -File .\build.ps1

# 2. Verify C++ tests pass
.\test_cpp.exe

# 3. Verify Python integration passes
python test_py.py

```

---

## 📝 Implementation Notes

### Why Static Linking?

The `-static` flag embeds MinGW's C++ runtime (libstdc++, libgcc) into the DLL, eliminating the need for external runtime dependencies. This makes the DLL portable.

### ctypes Type Mapping

| ctypes Type | C Type |
|-------------|--------|
| `ctypes.c_int` | `int` |
| `ctypes.c_void_p` | `void*` |
| `ctypes.c_char_p` | `char*` |
| `[]` (empty list) | `void` (no args) |
| `None` | `void` (no return) |

### When to Use extern "C"

- ✅ Exposing C++ functions to C, Python, or other languages
- ✅ Avoiding name mangling in shared libraries
- ✅ Creating stable ABI (Application Binary Interface)

---

## 🐛 Troubleshooting

### DLL Not Found

**Error:** `Could not find module 'library.dll'`

**Solution:** Ensure `library.dll` is compiled and in the working directory:
```powershell
g++ -shared -static -DBUILDING_LIBRARY -o library.dll library.cpp
```

### Missing libstdc++

**Error:** `The specified module could not be found` (at runtime)

**Solution:** Rebuild with `-static`:
```powershell
g++ -shared -static -DBUILDING_LIBRARY -o library.dll library.cpp
```

### Python Can't Find DLL

The test script uses absolute path:
```python
dll_path = os.path.abspath("library.dll")
dll = ctypes.CDLL(dll_path)
```

This works from any directory. Alternatively, add the DLL directory to `PATH`:
```powershell
$env:PATH += ";C:\path\to\project"
```

---

## 📚 References

- [Python ctypes Documentation](https://docs.python.org/3/library/ctypes.html)
- [GCC Manual: Creating Shared Libraries](https://gcc.gnu.org/onlinedocs/gcc/Link-Options.html#index-shared)
- [Windows DLL Export/Import](https://docs.microsoft.com/en-us/cpp/cpp/dllexport-dllimport)
- [extern "C" (C++ Name Mangling)](https://en.cppreference.com/w/cpp/language/language_linkage)

---

## 📄 License

Educational project for demonstrating C++/Python FFI integration.

