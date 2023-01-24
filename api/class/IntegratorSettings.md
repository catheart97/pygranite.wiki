<p align="right">
<img src="https://img.shields.io/badge/-CLASS-black?style=for-the-badge&logoColor=white" />
</p>


Use this class to create a settings object, which can be used to configure an `pygranite.IntegratorSettings` object.

Example:
```python
settings = pygranite.IntegratorSettings()
settings.Space = pygranite.Space.Space3D

# ...

integrator = pygranite.TrajectoryIntegrator(settings, loader, start_set)
```

> **Note**
> In the upper example a huge part of a valid configuration is left out.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-2D_only-yellow?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
SphereRadius : float = 0.0
```

Radius for spherical coordinate transform, when set to <= zero, spherical coordinates are disabled. (Default is 0)

The computation is done the following way:
$$\frac{d\lambda}{dt}=\frac{180u}{\pi R} \cdot \frac{1}{\cos\left(\phi\cdot\frac{2\pi}{360}\right)}$$
$$\frac{d\phi}{dt}=\frac{180 v}{\pi R}$$

where $u$ and $v$ denote the radial speeds and $\phi$ the current latitude position.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
Space : pygranite.Space = pygranite.Space.Space3D
```

Determines the integrator space. Must match with supplied data.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
Integrator : pygranite.Integrator = pygranite.Integrator.ClassicRungeKutta
```

Determines which integrator engine should be used to compute the trajectories.

<p>&nbsp;</p>


<p align="right">
<img src="https://img.shields.io/badge/-up_to_1.5.0-orange?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
InterpolateWindfields : bool = True
```

Determines if the simulation should interpolate between windfield timestamps or use a fixed one. 

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-since_1.5.0-green?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
WindfieldMode : pygranite.WindfieldMode = pygranite.WindfieldMode.Dynamic
```

Determines if the simulation should interpolate between windfield timestamps or use a fixed one. 

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
DeltaT : float = 1.0
```

The integration delta used.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python 
DataTimeDistance : float = 60.0
```

The time distance between consecutive windfields. Only relevant when `pygranite.WindfieldMode` is set to `pygranite.WindfieldMode.Dynamic`. 

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python 
GridScale : list = [25, 25, 25]
```

Specifies the scaling of the windfields in each component, either three oder two dimensional depending on `pygranite.Space`.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python 
Offset : list = [0, 0, 0]
```

Moves the domain accordingly. Needs to be either three oder two dimensional depending on `pygranite.Space`.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
SaveInterval : int = 1 
```

Determines in which steps particle positions should be saved.
* 0 $\Rightarrow$ Save only last
* 1 $\Rightarrow$ Save all
* 2 $\Rightarrow$ Save every 2 steps (aka 2* delta_t)
* ...

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
Reverse : bool = False
```

If set to true, all windfield data is multiplied by -1. Resulting in reversed computation. 

$$p(t) + \Delta t * v(p(t)) \rightarrow p(t) + \Delta t * v(p(t))$$

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-2D_only-yellow?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
BorderMode : pygranite.BorderMode = pygranite.BorderMode.Block
```

Determines how borders are handled.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
CurvatureMode : pygranite.CurvatureMode = pygranite.CurvatureMode.Off
```

Determines the behaviour of curvature computation.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
MaximumLength : float = 0.0
```

Determines after which distance computation should stop. Requiers an compatible AbortMode to be set.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
MaximumSimulationTime : float = 100.0
```

The maximum Time the simulation will run.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
AbortMode : pygranite.AbortMode = pygranite.AbortMode.Time
```

Specifies what simulation stop criteria is used.
In all cases the simulation will stop when, no windfield is left for computation (when using InterpolateWindfields) or when the time exceeds MaximumSimulationTime.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python 
MinimumAliveParticles : int = 0
```

The minimum amount of alive particles. A value of `0` disables checks.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
Topography : numpy.array(dtype=float) = numpy.array([])
```

If set, the algorithim will stop particles inside the provided topography. 

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-up_to_1.3.0-orange?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
AdditionalVolumes : list = []
```

If set, the algorithim will interpolate the value of the provided volume for each particle position.
Note, that the dimension must match the provided windfield data and that some identifiers are not allowed (see AdditionalCompute for more information).

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-up_to_1.5.0-orange?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
AdditionalVolumes : dict = {}
```

If set, the algorithim will interpolate the value of the provided volume (identified by a string key) for each particle position.
Note, that the dimension must match the provided windfield data and that some identifiers are not allowed (see AdditionalCompute for more information).

> **Note**
> Moved to the `DataLoader`.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-since_1.1.0-green?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
AdditionalCompute : list = []
```

If set, the algorithim will compute interpreted values for the given expressions (up to 2 (4 in $\geq$ 1.2.0)). 
Available operations: `+`, `*`, `/` and `-`.
The parser should handle dot operations before stroke, but as there are currently not that much test cases usage of `()`
is encouraged to avoid this at all.
You can specify constants: e.g. `1`, `1.2`, `-78`, etc.
The following gives a reference for build in tokens:

`x` - Particles x-position.

`y` - Particles y-position.

`z` - Particles z-position.

`cv` (`c` ($\leq$ 1.2.0)) - Individual curvature, requires `IndividualAndTotalCurvature` 

since 1.2.0 the following functions are supported:

`sqrt(..)`, `exp(..)`, `ln(..)`, `sin(..)`, `cos(..)`, `tan(..)`, `asin(..)`, `acos(..)`, `atan(..)` and `atan2(.., ..)`

Starting with 1.2.0 the following variable identifier names are not allowed (and will result in unexpected behaviour) (as these were/are used to identify AdditionalVolumes or AdditionalConstants):
`f0` - `f7` and `c0` - `c3`

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-since_1.2.0-green?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-up_to_1.5.0-orange?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python 
AdditionalConstants : dict = {}
```

A dictionary that maps variable identifiers to instances of `ComputeLoader`.
Make sure that you keep a reference in scope of each instance, as it is passed by reference.

> **Note**
> Some identifiers are not allowed (see: AdditionalCompute for more information).
> Moved to the new `DataLoader`.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-since_1.1.0-green?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
UpLiftMode : pygranite.UpLiftMode = pygranite.UpLiftMode.Off
```

Determines the behaviour of aerodynamic lift.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-since_1.5.0-green?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
AdditionalVolumeMode : pygranite.AdditionalVolumeMode = pygranite.AdditionalVolumeMode.Off
```

Determines the behaviour of additional volume interpolation. For more information see: `DataLoader`.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-since_1.5.0-green?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-property-purple?style=for-the-badge&logoColor=white" />
</p>

```python
ConstantsMode : pygranite.ConstantsMode = pygranite.ConstantsMode.Off
```

Determines the behaviour of additional compute constant interpolation. For more information see: `DataLoader`.