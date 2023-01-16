<p align="right">
<img src="https://img.shields.io/badge/-CLASS-black?style=for-the-badge&logoColor=white" />
</p>


<p align="right">
<img src="https://img.shields.io/badge/-constructor-black?style=for-the-badge&logoColor=white" />
</p>

```python
__init__(
    positions : numpy.ndarray(dtype=float) # The initial points for a simulation
) -> pygranite.TrajectorySet
```

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
trajectory(
    id : int # Trajectory ID
) -> numpy.ndarray(dtype=float) 
```

Returns the internally stored trajectory (as an array of points) for the specified id.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python 
trajectories() -> numpy.ndarray(dtype=float)
```

Returns all internally stored trajectories.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
cloud() -> numpy.ndarray(dtype=float)
```

Returns all trajectory points in shape of a point cloud.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
totalCurvatures() -> numpy.ndarray(dtype=float)
```

Returns array containing the computed curvature values if computed, throws exception if none available.

<p>&nbsp;</p>


<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>


```python
individualLengths() -> numpy.ndarray(dtype=float)
```

Returns an array containing the lengths of all trajectories in this dataset, if computed (requires `AbortMode` to be either `Length`or `FitLength`)

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
curvatures() -> numpy.ndarray(dtype=float)
```

Returns an array containing the individual curvature values for all points (**except** first and last timestep), if requested.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
volumeInfo(
    key : str # volume identifier
) -> numpy.ndarray(dtype=float)
```

Returns an array containing the interpolated volume values for each trajectory point (except first timestamp), if requested.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
computeInfo(
    id : int # Compute index.
) -> numpy.ndarray(dtype=float)
```

Returns an array containing the computed values for each trajectory point (except first timestamp), if requested.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
abortReasons() -> numpy.ndarray(dtype=float)
```

A list of `AbortReason` corresponding to each particle id, giving the reason why the computation stopped.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
lengthTrajectories() -> int
```

The number of trajectory points each trajectory contains.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
numberTrajectories() -> int
```

The number of trajectories in this dataset.

