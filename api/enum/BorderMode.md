<p align="right">
<img src="https://img.shields.io/badge/-enumeration-magenta?style=for-the-badge&logoColor=white" />
</p>

<p>&nbsp;</p>

```python
pygranite.BorderMode.Block
```
Stops computation at all borders of the domain immediately.
This does not stop the simulation, only the particle, which position will be copied over to maintain storage efficiency.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-2D_only-yellow?style=for-the-badge&logoColor=white" />
</p>

```python
pygranite.BorderMode.LoopX
```
Loops coordinates on the x axis using modulo operations.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-2D_only-yellow?style=for-the-badge&logoColor=white" />
</p>

```python
pygranite.BorderMode.LoopY
```
Loops the y direction (same as `Block` when using sphere coordinates.).

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-2D_only-yellow?style=for-the-badge&logoColor=white" />
</p>

```python
pygranite.BorderMode.LoopXY
```
When using spherical coordinates, the x axis is looped using modulo operations, while an overlap of the y axis results in a reflection and an additional offset of $`180°`$ in the x direction.

Loops x and y axis using modulo when not using spherical coordinates.