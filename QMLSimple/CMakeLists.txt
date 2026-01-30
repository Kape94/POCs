cmake_minimum_required(VERSION 3.24)
project(QMLSimple LANGUAGES CXX)

set(CMAKE_PREFIX_PATH "${CMAKE_CURRENT_SOURCE_DIR}/deps/Qt6/6.10.1/macos/")
find_package(Qt6 REQUIRED COMPONENTS Core Gui Qml Quick)

qt_standard_project_setup()

qt_add_executable(${PROJECT_NAME} main.cpp)

target_link_libraries(${PROJECT_NAME} PRIVATE
    Qt6::Gui
    Qt6::Qml
    Qt6::Quick
)

set_target_properties(${PROJECT_NAME} PROPERTIES
    MACOSX_BUNDLE TRUE
)

qt_add_qml_module(${PROJECT_NAME}
    URI Main
    VERSION 1.0
    QML_FILES main.qml
)