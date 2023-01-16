<p align="right">
<img src="https://img.shields.io/badge/-CLASS-black?style=for-the-badge&logoColor=white" />
</p>

Class that manages the integration process.

<p align="right">
<img src="https://img.shields.io/badge/-constructor-black?style=for-the-badge&logoColor=white" />
</p>

```python
__init__(
    settings : pygranite.IntegratorSettings, # IntegratorSettings instance
    loader : pygranite.DataLoader, # User implemented 'DataLoader'
    set : pygranite.TrajectorySet # TrajectorySet instance containing initial particle positions.
) -> pygranite.TrajectoryIntegrator
```

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
compute() -> pygranite.TrajectorySet
```

Runs the simulation on the GPU. Returns a `TrajectorySet` instance with all computed data.

