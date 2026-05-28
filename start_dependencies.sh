#!/bin/bash

# list of required Python libraries
required_libraries=("matplotlib" "numpy" "pandas" "openmeteo_requests" "requests_cache" "retry_requests")

# check if a library is installed
is_library_installed() {
    python3 -c "import $1" &>/dev/null
}

# install a library
install_library() {
    echo "Installing $1..."
    sudo pip install "$1"
}

# check if each required library is installed, and install if not
for library in "${required_libraries[@]}"; do
    if ! is_library_installed "$library"; then
        install_library "$library"
    fi
done

# run main.py
python3 main.py

