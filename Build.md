The application can be build for Windows 10 systems and linux distributions supporting CUDA 11.3.
macOS is not supported.

## prerequisites

### Windows 

**NOTE** That the first import of the application will be slow due to caching.

* CUDA capable GPU (compute capability $\geq$ 7.5)
* CUDA Toolkit 12.0
* At least 16GB RAM
* Visual Studio 2022
* Python $\geq$ 3.6 
* cmake >= 3.12
* ninja
* At least 2-3 hours of your time 

Every command needs to be run from a native x64 dev cmd prompt.

**NOTE** You might have to remove or move the python debugging libraries (which should be in PYTHON_INSTALL_DIR/libs), because pybind11 might not be able to resolve the correct library. 

### Linux 

* CUDA compatible Linux distribution
* CUDA capable GPU (compute capability $\geq$ 7.5)
* CUDA Toolkit 12.0
* At least 16GB RAM
* Python >= 3.6 with pip
* cmake >= 3.12
* ninja
* At least 2-3 hours of your time 

**NOTE** Depending on your distribution and/or configuration you might have to change usages of `python` to `python3` and `pip` to `pip3`.

## verify build environment

First, clone the repository:
```
git clone --recurse-submodules git@github.com:catheart97/pygranite.git
cd pygranite
```

Run cmake first to ensure your build system is setup correctly.
To do this execute the following commands from the projects root directory.

```sh
mkdir build
cd build
cmake .. -G Ninja -DCODEGEN_SHORTEN=ON
cmake --build . --parallel 12 --config Release
```

if the process completes without any issues, navigate back to the projects root directory (using `cd ..`). 

## *developent* build

Execute 

```sh
pip install -e .
```

to install the package (in development mode).

`pygranite` is then available inside the current python environment. 

## *distribution* build

To create an installable wheel run:

```sh
python -m build -w -n
```

This will create the wheel for your platform in the folder `dist`.
