from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout

class MyQtProject(ConanFile):
    name = "my_qt_project"
    version = "1.0"
    settings = "os", "compiler", "build_type", "arch"
    
    # Use the new Conan 2.0 generators
    generators = "CMakeDeps"

    def requirements(self):
        # Specify Qt version. You can add components here if needed.
        self.requires("qt/6.10.1")

    def build_requirements(self):
        self.tool_requires("cmake/3.27.0")

    def generate(self):
        tc = CMakeToolchain(self)

        qt_path = self.dependencies["qt/6.10.1"].package_folder
        print("Qt path -----------------------")
        print(qt_path)

        tc.variables["CMAKE_PREFIX_PATH"] = qt_path
        tc.generate()

    def layout(self):
        # This helper sets up the standard 'build' folder structure
        cmake_layout(self)

    def configure(self):
        # self.options["qt"].shared = True
        self.options["qt"].qtdeclarative = True

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
