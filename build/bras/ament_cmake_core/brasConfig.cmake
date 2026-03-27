# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_bras_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED bras_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(bras_FOUND FALSE)
  elseif(NOT bras_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(bras_FOUND FALSE)
  endif()
  return()
endif()
set(_bras_CONFIG_INCLUDED TRUE)

# output package information
if(NOT bras_FIND_QUIETLY)
  message(STATUS "Found bras: 0.0.0 (${bras_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'bras' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT bras_DEPRECATED_QUIET)
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(bras_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${bras_DIR}/${_extra}")
endforeach()
