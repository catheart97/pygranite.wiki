<img src="assets/granite.png" width="60" align="right" style="display:block;"/>

Welcome to the wiki pages, which contain documentation for the pygranite library, which is a library for fast trajectory computation of particles inside of windfields using cuda hardware acceleration based on Granite.

## system requirements

* Windows 10/11 or linux distribution (e.g. ubuntu 20.04.1 LTS)
* CUDA capable GPU (compute capability >= 6.1)
* proprietary nvidia drivers installed (make sure you run an recent version)
* Python >=3.7

## prebuild wheels / binaries

Prebuild wheels are available for python 3.7, 3.8 and 3.9 (manylinux / Windows AMD64).
Go to [releases](https://gitlab.rlp.net/granite/pygranite/-/releases) to download them.

Simply run 

```bash
pip install ../pygranite-X.X.X-cpXX-cpXX-PLATFORM.whl
```

to install the package.

## build yourself & contribute

The build instruction can be found [here](Build-&-Contributions).

## changelog

The changelog can be found [here](Changelog).

## run a sample

Samples can be found [here](https://gitlab.rlp.net/granite/pygranite/-/tree/main/samples).

Most of the samples require additional libraries (like ``numpy`` or ``vedo``), run (inside a your environment of choice)
```bash
pip install matplotlib vedo numpy netCDF4
``` 
to install these dependencies (`cartopy` and `matplotlib` aree necessary as well for some 2D samples).

To run an example file simply execute (inside your environment of choice where you installed pygranite). You may have to adjust `python` to `python3`.
```sh
python samples/<sample_of_your_choice>.py
``` 

## api documentation

Can be found here in the wiki (see sidebar).

## tutorial

A tutorial, going step by step through an example can be found here: [3D](tutorials/Getting-Started-3D) and [2D](tutorials/Getting-Started-2D).