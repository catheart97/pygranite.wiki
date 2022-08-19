> class

## Constructors

### `__init__(...)`
---
> `PARAMETER`

|name       | type                          | description                                                       |
|-----------|-------------------------------|-------------------------------------------------------------------|
|settings   | pygranite.IntegratorSettings  | IntegratorSettings object instance                                |
|loader     | pygranite.WindfieldLoader     | User implemented version of `WindfieldLoader` supplying the data. |
|set        | pygranite.TrajectorySet       | TrajectorySet instance containing initial particle positions.     |

> `RETURN` Object instance.

Create a new object. 

<p>&nbsp;</p>

## Methods

### `compute()`
---

> `PARAMETER`

> `RETURN`  TrajectorySet instance with the simulated particles and (if configured) additional simulation data.

Runs the simulation on the GPU. 