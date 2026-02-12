#ifndef LIBRARY_H
#define LIBRARY_H

#ifdef _WIN32
  #ifdef BUILDING_LIBRARY
    #define LIBRARY_API __declspec(dllexport)
  #else
    #define LIBRARY_API __declspec(dllimport)
  #endif
#else
  #define LIBRARY_API
#endif

#ifdef __cplusplus
extern "C" {
#endif

LIBRARY_API void hello_world(void);
LIBRARY_API int add(int a, int b);

#ifdef __cplusplus
}
#endif

#endif // LIBRARY_H
