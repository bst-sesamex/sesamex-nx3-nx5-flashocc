cmake_minimum_required(VERSION 3.15)
project(flashocc_deploy VERSION 0.0.1)

# Common setup
include("${CMAKE_CURRENT_SOURCE_DIR}/tools/cmake/common_setup.cmake")

add_executable(flashocc-infer ${sources})
# No stdc++fs: the runner must not use std::filesystem (see src/main.cpp).
target_link_libraries(flashocc-infer ${OpenCV_LIBS} ${BSNN_LIB} ${BSRPC_LIB} pthread dl)
target_link_opencv_sysroot_math(flashocc-infer)
target_link_options(flashocc-infer PRIVATE $<$<CONFIG:Release>:-s>)

install(TARGETS flashocc-infer DESTINATION ${CMAKE_CURRENT_SOURCE_DIR}/prebuild/app)
