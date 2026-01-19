cmake -S C_Library -B C_Library/build
cmake --build C_Library/build 

cp ./C_Library/build/libtest.so .