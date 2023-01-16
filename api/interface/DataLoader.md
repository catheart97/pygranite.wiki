<p align="right">
<img src="https://img.shields.io/badge/-interface-beige?style=for-the-badge&logoColor=white" />
</p>

Interface used to provide windfield and other data for a simulation run.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-constructor-black?style=for-the-badge&logoColor=white" />
</p>

```python
__init__() -> DataLoader
```

Constructor for inheritance.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
step() -> bool
```

This function should update the internal structure of your class for the next *windfield-timestep*. Return `True` if successful, `False` otherwise.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
windfield() -> bool
```

Should return a list of either two or three (depending on space) windfields in order (x, y, [z]) for the current *windfield-timestep*.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
additionalVolumes() -> dict[str: numpy.ndarray(dtype=float)]
```

Should return a dictionary mapping the variable identifiers to volumes. It is expected that the identifiers stay constant during the entire simulation run.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
constants() -> dict[str: numpy.ndarray(dtype=float)]
```

Should return a dictionary mapping the variable identifiers to compute constants for each particle. It is expected that the identifiers stay constant during the entire simulation run.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
uplift() -> numpy.ndarray(dtype=float)
```

When using a different UpLiftMode than Off, this has to provide an array with the number of particles in your simulation fitting the space dimension.
