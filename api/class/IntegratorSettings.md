> class

Use this class to create a settings object, which can be used to configure an `pygranite.IntegratorSettings` object.

Example:
```python
settings = pygranite.IntegratorSettings()
settings.Space = pygranite.Space.Space3D

# ...

integrator = pygranite.TrajectoryIntegrator(settings, loader, start_set)
```

In the upper example a lot of needed configuration is left out.

<p>&nbsp;</p>

## Properties

### `SphereRadius : float`
--- 
[![Generic badge](https://img.shields.io/badge/2D-only-brightgreen)](2D) 
[![Generic badge](https://img.shields.io/badge/Default-0.0-yellow)](Default:0.0)

Radius for spherical coordinate transform, when set to <= zero, spherical coordinates are disabled. (Default is 0)

The computation is done the following way:
```math
\frac{d\lambda}{dt}=\frac{180u}{\pi R} \cdot \frac{1}{\cos\left(\phi\cdot\frac{2\pi}{360}\right)}
```
```math
\frac{d\phi}{dt}=\frac{180 v}{\pi R}
```
where $`u`$ and $`v`$ denote the radial speeds and $`\phi`$ the current latitude position.

<p>&nbsp;</p>

### `Space : pygranite.Space`
---
[![Generic badge](https://img.shields.io/badge/Default-Space3D-yellow)](Default:Space3D)

Determines the integrator space. Must match with supplied data. (Default is Space3D)

<p>&nbsp;</p>

### `Integrator : pygranite.Integrator`
---
[![Generic badge](https://img.shields.io/badge/Default-ClassicRungeKutta-yellow)](Default:ClassicRungeKutta)

Determines which integrator engine should be used to compute the trajectories.

<p>&nbsp;</p>

### `InterpolateWindfields : bool`
---
[![Generic badge](https://img.shields.io/badge/Default-True-yellow)](Default:True)

Determines if the simulation should interpolate between windfield timestamps or use a fixed one (the first provided by your WindfieldLoader Instance).

<p>&nbsp;</p>

### `TimeDelta : float`
---
[![Generic badge](https://img.shields.io/badge/Default-1.0-yellow)](Default:1.0)

The integration delta used.

<p>&nbsp;</p>

### `WindfieldTimeDistance : float`
---
[![Generic badge](https://img.shields.io/badge/Default-60.0-yellow)](Default:60.0)

The integration delta used.

<p>&nbsp;</p>

### `GridScale : list`
---
[![Generic badge](https://img.shields.io/badge/Default-[25,25,25]-yellow)](Default:[25,25,25])

Specifies the scaling of the windfield in each component, needs to have at lest dimension elements.

<p>&nbsp;</p>

### `Offset : list`
---
[![Generic badge](https://img.shields.io/badge/Default-[0,0,0]-yellow)](Default:[0,0,0])

Specifies the offset which is applied to particles (moves the domain accordingly).

<p>&nbsp;</p>

### `SaveInterval : int`
---
[![Generic badge](https://img.shields.io/badge/Default-1-yellow)](Default:1)

Determines in which steps particle positions should be saved.
* 0 $`\Rightarrow`$ Save only last
* 1 $`\Rightarrow`$ Save all
* 2 $`\Rightarrow`$ Save every second
* etc.

<p>&nbsp;</p>

### `Reverse : bool`
---
[![Generic badge](https://img.shields.io/badge/Default-False-yellow)](Default:False)

If set to true, all windfield data is multiplied by -1. Resulting in reversed computation. 

```math
p(t) + \Delta t * v(p(t)) \rightarrow p(t) + \Delta t * v(p(t))
```

<p>&nbsp;</p>

### `BorderMode : pygranite.BorderMode`
---
[![Generic badge](https://img.shields.io/badge/2D-only-brightgreen)](2D)
[![Generic badge](https://img.shields.io/badge/Default-Block-yellow)](Default:Block)

Determines how borders are handled (Only 2D).

<p>&nbsp;</p>

### `CurvatureMode : pygranite.CurvatureMode`
---
[![Generic badge](https://img.shields.io/badge/Default-Block-yellow)](Default:Block)

Determines the behaviour of curvature computation.

<p>&nbsp;</p>

### `MaximumLength : float`
---
[![Generic badge](https://img.shields.io/badge/Default-0.0-yellow)](Default:0.0)

Determines after which distance computation should stop. Requiers an corresponding AbortMode.

<p>&nbsp;</p>

### `MaximumSimulationTime : float`
---
[![Generic badge](https://img.shields.io/badge/Default-100.0-yellow)](Default:100.0)

The maximum Time the simulation will run.

<p>&nbsp;</p>

### `AbortMode : pygranite.AbortMode`
---
[![Generic badge](https://img.shields.io/badge/Default-Block-yellow)](Default:Block)

Specifies what simulation stop criteria is used.
In all cases the simulation will stop when, no windfield is left for computation (when using InterpolateWindfields) or when the time exceeds MaximumSimulationTime.

<p>&nbsp;</p>

### `MinimumAliveParticles : int`
---
[![Generic badge](https://img.shields.io/badge/Default-0-yellow)](Default:0)

The minimum amount of alive particles. Default is 0, which disables checks.

<p>&nbsp;</p>

### `Topography : numpy.array(dtype=float)`
---
[![Generic badge](https://img.shields.io/badge/3D-only-brightgreen)](3D) 
[![Generic badge](https://img.shields.io/badge/Default-numpy.array([])-yellow)](numpy.array([]))

If set, the algorithim will stop particles inside the provided topography. 

<p>&nbsp;</p>

### `AdditionalVolumes : dict`
---
[![Generic badge](https://img.shields.io/badge/Default-[]-yellow)]([])

If set, the algorithim will interpolate the value of the provided volume (identified by a string key $`\geq`$ 1.3.0, previously list only) for each particle position.
Note, that the dimension must match the provided windfield data and that some identifiers are not allowed (see AdditionalCompute for more information).

<p>&nbsp;</p>

### `AdditionalCompute : list` ($`\geq`$ 1.1.0)
---
[![Generic badge](https://img.shields.io/badge/Default-[]-yellow)]([])

If set, the algorithim will compute interpreted values for the given expressions (up to 2 (4 in $`\geq`$ 1.2.0)). 
Available operations: `+`, `*`, `/` and `-`.
The parser should handle dot operations before stroke, but as there are currently not that much test cases usage of `()`
is encouraged to avoid this at all.
You can specify constants: `1`, `1.2`, `-78`, etc.
The following gives a reference for build in tokens:

`x` - Particles x-position.

`y` - Particles y-position.

`z` - Particles z-position.

`cv` - Individual curvature, requires `IndividualAndTotalCurvature` (`c` $`\leq`$ 1.2.0)

($`\geq`$ 1.2.0)
`sqrt(..)`, `exp(..)`, `ln(..)`, `sin(..)`, `cos(..)`, `tan(..)`, `asin(..)`, `acos(..)`, `atan(..)` and `atan2(.., ..)`

The following variable identifier names are not allowed (and will result in unexpected behaviour):
`f0` - `f7` and `c0` - `c3`

<p>&nbsp;</p>

### `AdditionalConstants : dict`

[![Generic badge](https://img.shields.io/badge/Default-[]-yellow)]({})

A dictionary that maps variable identifiers to instances of `ComputeLoader`.
Make sure that you keep a reference in scope of each instance, as it is passed by reference.

Note that some identifiers are not allowed (see: AdditionalCompute for more information).

<p>&nbsp;</p>

### `UpLiftMode : pygranite.UpLiftMode` ($`\geq`$ 1.1.0)

[![Generic badge](https://img.shields.io/badge/Default-[]-yellow)](pygranite.UpLiftMode.Off)

Determines the behaviour of aerodynamic lift.