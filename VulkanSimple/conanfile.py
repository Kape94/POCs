from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout
from conan.tools.env import Environment
import os

class VulkanSimpleRecipe(ConanFile):
    name = "vulkan_simple_project"
    version = "1.0"
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeDeps", "CMakeToolchain"

    def requirements(self):
        self.requires("vulkan-headers/1.4.313.0")
        self.requires("vulkan-loader/1.4.313.0")
        if self.settings.os == "Macos":
            self.requires("moltenvk/1.3.0")

    def build_requirements(self):
        self.tool_requires("cmake/3.27.0")

    def layout(self):
        cmake_layout(self)

    def generate(self):
        moltenvk_path = self.dependencies["moltenvk"].package_folder
        icd_path = os.path.join(moltenvk_path, "lib", "MoltenVK_icd.json")
        
        self.output.info(f"VULKAN_ICD_FILE_PATH: {icd_path}")
        with open("vulkan_env.sh", "w") as f:
            f.write(f'export VK_ICD_FILENAMES="{icd_path}"')

        env = Environment()

        env.define("VK_ICD_FILENAMES", icd_path)
        env.vars(self, scope="run").save_script("moltenvk_env")
            
    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()