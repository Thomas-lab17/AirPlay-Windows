cmake_minimum_required(VERSION 3.16)
project(AirPlayGUI LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(Qt6 COMPONENTS Core Widgets REQUIRED)

# build uxplay as a static library
add_subdirectory(libuxplay)

set(CMAKE_AUTOMOC ON)
# the WIN32 flag here tells Windows this is a GUI app, not a Console app
add_executable(AirPlay-Windows WIN32
    src/main.cpp
    src/mainwindow.cpp
    src/airplayworker.cpp
    src/mdns_responder.cpp
    src/resources.rc
)

target_link_libraries(AirPlay-Windows PRIVATE
    Qt6::Core
    Qt6::Widgets
    uxplay
)

target_include_directories(AirPlay-Windows PRIVATE
    ${CMAKE_SOURCE_DIR}/libuxplay
)
