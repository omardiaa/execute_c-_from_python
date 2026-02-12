# Build script for Windows with MSYS2 g++

# Compile the shared library (DLL)
Write-Host "Building library.dll..." -ForegroundColor Green
g++ -shared -static -DBUILDING_LIBRARY -o library.dll library.cpp
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to compile library.dll" -ForegroundColor Red
    exit 1
}
Write-Host "[OK] library.dll created" -ForegroundColor Green

# Compile the C++ test executable
Write-Host "`nBuilding test_cpp.exe..." -ForegroundColor Green
g++ -o test_cpp.exe test_cpp.cpp -L. -llibrary
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to compile test_cpp.exe" -ForegroundColor Red
    exit 1
}
Write-Host "[OK] test_cpp.exe created" -ForegroundColor Green

# Run C++ tests
Write-Host "`nRunning C++ tests..." -ForegroundColor Cyan
.\test_cpp.exe
if ($LASTEXITCODE -ne 0) {
    Write-Host "C++ tests failed" -ForegroundColor Red
    exit 1
}

# Run Python tests
Write-Host "`nRunning Python tests..." -ForegroundColor Cyan
python test_py.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "Python tests failed" -ForegroundColor Red
    exit 1
}

Write-Host "`n[OK] All tests passed!" -ForegroundColor Green
