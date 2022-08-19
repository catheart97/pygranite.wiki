> enumeration 

<p>&nbsp;</p>

## Members

### `Off`
--- 
No curvature is computed at all.

<p>&nbsp;</p>

### `TotalCurvature`
--- 
[![Generic badge](https://img.shields.io/badge/3D-only-brightgreen)](3D) 

TotalCurvature is computed in the standard fashion using the second derivative.

Each individual curvature value is given by:
```math
\kappa(t) = \frac{\mid r'(t) \times r''(t) \mid}{\mid r'(t) \mid^3}
```
Leading to the following summation:
```math 
\kappa_{total} = \sum_{t \in T} \kappa(t) \cdot 0.5 \cdot \left( \mid p(t) - p(t - \Delta t) \mid + \mid p(t + \Delta t) - p(t) \mid \right) \approx \int \kappa(s) \text{d} s
```
where $`T := \{ \Delta t, 2 \cdot \Delta t, \ldots, (n - 2) \cdot \Delta t \}`$ and $`n`$ denoting the number of trajectory points.

<p>&nbsp;</p>

### `FastTotalCurvature`
--- 

Total curvature is computed using the angle and method.

The total curvature is approximated using the angle between two consecutive trajectory points:
```math
\kappa_{total} \approx \sum_{t \in T} \angle (p(t) - p(t - \Delta t)) (p(t + \Delta t) - p(t)) 
```

This version is in theory faster than the other one.

<p>&nbsp;</p>

### `IndividualAndTotalCurvature`
--- 
[![Generic badge](https://img.shields.io/badge/3D-only-brightgreen)](3D) 

Total curvature and curvature values for each trajectory point are computed. (See `TotalCurvature` for an explaination of the math)