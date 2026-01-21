#include <iostream>
#include <Metal/Metal.hpp>

int main() {
    // Create a device (GPU)
    MTL::Device* device = MTL::CreateSystemDefaultDevice();
    
    if (!device) {
        std::cerr << "Metal is not supported on this device." << std::endl;
        return 1;
    }

    std::cout << "Metal is ready! Using GPU: " 
              << device->name()->utf8String() << std::endl;

    device->release();
    return 0;
}