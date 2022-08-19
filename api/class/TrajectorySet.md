> class

## Constructors

### `__init__(...)`
---
> `PARAMETER`

|name       | type                          | description                                                       |
|-----------|-------------------------------|-------------------------------------------------------------------|
|positions  | numpy.array(dtype=float)      | The initial points for the simulation                             |


> `RETURN` Object instance.

Create a new object. 

<p>&nbsp;</p>

## Methods

### `trajectory(...)`
---

> `PARAMETER`

|name       | type                          | description                                                       |
|-----------|-------------------------------|-------------------------------------------------------------------|
|id         | int                           | Trajectory id.                                                    |

> `RETURN`  numpy.array(dtype=float) containing the trajectory for the provided id.

Returns the internally stored trajectory (as an array of points) for the specified id, corresponding to the start point with this index.

<p>&nbsp;</p>

### `trajectories()`
---

> `PARAMETER`

> `RETURN`  numpy.array(dtype=float) containing all trajectories stored in the dataset.

Returns all internally stored trajectories.

<p>&nbsp;</p>

### `cloud()`
---

> `PARAMETER`

> `RETURN`  numpy.array(dtype=float) containing all points in the dataset.

Returns all trajectory points in shape of a point cloud.

<p>&nbsp;</p>

### `totalCurvatures()`
---

> `PARAMETER`

> `RETURN`  numpy.array(dtype=float) containing the computed curvature values if computed, throws exception if none available.

<p>&nbsp;</p>

### `individualLengths()`
---

> `PARAMETER`

> `RETURN`  numpy.array(dtype=float) containing the lengths of all trajectories in this dataset, if computed (requires `AbortMode` to be either `Length`or `FitLength`)

<p>&nbsp;</p>

### `curvatures()`
---

> `PARAMETER`

> `RETURN`  numpy.array(dtype=float) containing the individual curvature values for all points (except first and last timestep), if requested.

<p>&nbsp;</p>

### `volumeInfo(...)`
---

> `PARAMETER`

|name       | type                          | description                                                       |
|-----------|-------------------------------|-------------------------------------------------------------------|
|id         | string                        | Volume id.                                                        |

> `RETURN`  numpy.array(dtype=float) containing the interpolated volume values for each trajectory point (except first timestamp), if requested.

<p>&nbsp;</p>

### `computeInfo(...)`
---

> `PARAMETER`

|name       | type                          | description                                                       |
|-----------|-------------------------------|-------------------------------------------------------------------|
|id         | int                           | Compute id.                                                       |

> `RETURN`  numpy.array(dtype=float) containing the computed values for each trajectory point (except first timestamp), if requested.

<p>&nbsp;</p>

### `abortReasons()`
---

> `PARAMETER`

> `RETURN`  A list of `AbortReason` corresponding to each particle id, giving the reason why the computation stopped.

<p>&nbsp;</p>

### `lengthTrajectories()`
---

> `PARAMETER`

> `RETURN`  int The number of trajectory points each trajectory contains.

<p>&nbsp;</p>

### `numberTrajectories()`
---

> `PARAMETER`

> `RETURN`  int The number of trajectories in this dataset.

