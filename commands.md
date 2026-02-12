# Build & Test Commands

## 1. Build the DLL (Shared Library)

```powershell
g++ -shared -static -DBUILDING_LIBRARY -o library.dll library.cpp
```

**Responsible for:** Compiling `library.cpp` into a Windows DLL

**Flags:**
- `-shared` — Create a shared library (`.dll`)
- `-static` — Statically link C++ runtime (libstdc++, libgcc) into the DLL
- `-DBUILDING_LIBRARY` — Define macro to export symbols for DLL creation
- `-o library.dll` — Output file name
- `library.cpp` — Source file to compile

**Output:** `library.dll` (~2.9 MB)

---

## 2. Build C++ Test Executable

```powershell
g++ -o test_cpp.exe test_cpp.cpp -L. -llibrary
```

**Responsible for:** Compiling and linking `test_cpp.cpp` against `library.dll`

**Flags:**
- `-o test_cpp.exe` — Output executable name
- `test_cpp.cpp` — Test source file
- `-L.` — Search for libraries in current directory
- `-llibrary` — Link against `liblibrary.a` (import lib) or `library.dll`

**Output:** `test_cpp.exe` (~136 KB)

---

## 3. Run C++ Tests

```powershell
.\test_cpp.exe
```

**Responsible for:** Executing C++ unit tests

**Tests performed:**
- `test_hello_world()` — Verify library loads and executes
- `test_add_basic()` — Verify `add(3, 5) == 8`
- `test_add_negative()` — Verify `add(-1, 1) == 0`
- `test_add_zero()` — Verify `add(0, 0) == 0`
- `test_add_large_numbers()` — Verify `add(1000, 2000) == 3000`

**Expected output:**
```
=== C++ Test Suite ===
...all tests passed...
=== All C++ tests passed! ===
```

---

## 4. Run Python Tests

```powershell
python test_py.py
```

**Responsible for:** Testing Python integration with the DLL via ctypes

**Tests performed:**
- Load `library.dll` using `ctypes.CDLL()`
- Define function signatures for `hello_world()` and `add()`
- Run same 5 test cases as C++, but from Python

**Expected output:**
```
=== Python Test Suite ===
...all tests passed...
=== All Python tests passed! ===
```

## Quick Reference

| Command | Purpose | Output |
|---------|---------|--------|
| `g++ -shared -static -DBUILDING_LIBRARY -o library.dll library.cpp` | Build DLL | `library.dll` |
| `g++ -o test_cpp.exe test_cpp.cpp -L. -llibrary` | Build C++ tests | `test_cpp.exe` |
| `.\test_cpp.exe` | Run C++ tests | Test results |
| `python test_py.py` | Run Python tests | Test results |
| `powershell -ExecutionPolicy Bypass -File .\build.ps1` | **Full build pipeline** | All compiled + tested |

`