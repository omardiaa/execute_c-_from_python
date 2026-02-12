cmake_minimum_required(VERSION 3.10)
project(library_project)

# Set C++ standard
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Create the shared library (DLL)
add_library(library SHARED library.cpp)

# Define export symbol for DLL on Windows
target_compile_definitions(library PRIVATE LIBRARY_EXPORTS)

# Set properties for Windows DLL
if(WIN32)
    set_target_properties(library PROPERTIES
        PREFIX ""
        SUFFIX ".dll"
    )
endif()

# Create the C++ test executable
add_executable(test_cpp test_cpp.cpp)

# Link test_cpp against the library
target_link_libraries(test_cpp PRIVATE library)

# On Windows, we need proper DLL linking
if(WIN32)
    target_compile_definitions(test_cpp PRIVATE LIBRARY_EXPORTS=0)
endif()

# Enable position-independent code
if(NOT WIN32)
    set_target_properties(library PROPERTIES POSITION_INDEPENDENT_CODE ON)
endif()
