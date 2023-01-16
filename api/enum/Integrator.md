<p align="right">
<img src="https://img.shields.io/badge/-enumeration-magenta?style=for-the-badge&logoColor=white" />
</p>

<p>&nbsp;</p>

```python
pygranite.Integrator.ExplicitEuler
```

Uses a simple euler forward or backward integrator for trajectory integration.

$$p(t + \Delta t) = p(t) + \Delta t \cdot v(p(t))$$

where $v(p(t))$ is the interpolated value of the windfield.

<p>&nbsp;</p>

```python
pygranite.Integrator.ClassicRungeKutta
```

Uses the classic runge kutta integrator for trajector computation.

For the math see [here](https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods#The_Runge%E2%80%93Kutta_method).

> **NOTE** When using spherical coordinate transform, the transform is applied before each windfield lookup.

<p>&nbsp;</p>