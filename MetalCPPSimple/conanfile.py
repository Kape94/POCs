from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout

class MetalCPPSimpleRecipe(ConanFile):
    name = "metal_cpp_simple"
    version = "1.0"
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeDeps", "CMakeToolchain"

    def requirements(self):
        self.requires("metal-cpp/26")

    def layout(self):
        cmake_layout(self)

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()