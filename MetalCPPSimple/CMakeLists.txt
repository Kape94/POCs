cmake_minimum_required(VERSION 3.15)
project(MetalCppSimple CXX)

# Set C++17 as the minimum (required by Metal-cpp)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find Conan dependencies
find_package(metal-cpp REQUIRED)

add_executable(${PROJECT_NAME} 
    src/main.cpp 
    src/metal_impl.cpp
)

# Link Metal-cpp and required system frameworks
target_link_libraries(${PROJECT_NAME} PRIVATE 
    metal-cpp::metal-cpp
    "-framework Foundation"
    "-framework Metal"
    "-framework QuartzCore"
)