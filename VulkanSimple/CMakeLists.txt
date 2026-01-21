cmake_minimum_required(VERSION 3.15.0)
project(VulkanSimpleProject CXX)

set(CMAKE_CXX_STANDARD 17)

# Find Conan packages
find_package(VulkanLoader)
find_package(moltenvk)
find_package(VulkanHeaders)
#target_link_libraries(... Vulkan::Loader moltenvk::moltenvk vulkan-headers::vulkan-headers)

# find_package(VulkanHeaders REQUIRED)
# find_package(vulkan-loader REQUIRED)

add_executable(${PROJECT_NAME} src/main.cpp)

# Link the Vulkan Loader
#target_link_libraries(${PROJECT_NAME} PRIVATE 
#    Vulkan
#)

target_link_libraries(${PROJECT_NAME} PRIVATE Vulkan::Loader moltenvk::moltenvk vulkan-headers::vulkan-headers)
