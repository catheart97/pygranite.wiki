> class

This class provides a way to compute the Cauchy Green Tensor directly on the GPU.
**NOTE** Currently this implementation has floating point precision issues.

<p>&nbsp;</p>

## Constructors

### `__init__(...)`
---
> `PARAMETER`

|name       | type                           | description                                                       |
|-----------|--------------------------------|-------------------------------------------------------------------|
|settings   | pygranite.IntegratorSettings   | IntegratorSettings object instance                                |
|loader     | pygranite.WindfieldLoader      | User implemented version of `WindfieldLoader` supplying the data. |
|cgprops    | pygranite.CauchyGreenProperties| Configuration for the Cauchy-Green tensor computation.            |

> `RETURN` Object instance.

Create a new object. 

<p>&nbsp;</p>

## Methods

### `compute()`
---

> `PARAMETER`

> `RETURN`  numpy.array(dtype=float) containing the computed tensors for the specified grid.

For a given grid point `z_0` and offset values $`\Delta\lambda`$ and $`\Delta\phi`$ the Cauchy-Green tensor is computes as follows:

Four slightly off positioned points are computed:
```math
a_0 =  (z_{0,x} + \Delta\lambda, z_{0,y}) \quad
b_0 =  (z_{0,x} - \Delta\lambda, z_{0,y}) \quad
c_0 =  (z_{0,x}, z_{0,y} + \Delta\phi) \quad
d_0 =  (z_{0,x}, z_{0,y} - \Delta\phi) 
```

For all these their corresponding trajectory positions (after a specific time) are computed: $`z_1, a_1, b_1, c_1, d_1`$.

Leading to the zonal and meridional parts of the derivative:
```math
\frac{\partial D\varphi}{\partial \lambda}(z_0) = \frac{b_1 - a_1}{2\cdot \Delta\lambda}
```
```math
\frac{\partial D\varphi}{\partial \phi}(z_0) = \frac{d_1 - c_1}{2\cdot \Delta\phi}
```
```math
D\varphi(z_0) = \left(\frac{\partial D\varphi}{\partial \lambda}(z_0),\frac{\partial D\varphi}{\partial \phi}(z_0)\right)
```

But as these values need to be retransformed in the correct coordinate system, the CauchyGreen tensor is:

```math
\left(\begin{matrix}  \frac{1}{\cos(\phi_0)}& 0\\ 0 & 1 \end{matrix} \right)\cdot
D\varphi(z_0)^T
\cdot 
\left(\begin{matrix}  \cos(\phi_1)^2 & 0\\ 0 & 1 \end{matrix} \right)\cdot
D\varphi(z_0) \cdot
\left(\begin{matrix} \frac{1}{\cos(\phi_0)} & 0\\ 0 & 1 \end{matrix} \right)
```

These matrix multiplication was further simplified to reduce floating point operations.