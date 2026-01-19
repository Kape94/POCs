cmake_minimum_required(VERSION 3.10)

project(c_library C)

add_library(test 
    SHARED
        lib.c
)

set_target_properties(test PROPERTIES C_STANDARD 11)
set_target_properties(test PROPERTIES C_STANDARD_REQUIRED ON)