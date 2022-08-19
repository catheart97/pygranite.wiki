> enumeration 

<p>&nbsp;</p>

## Members

### `Block`
--- 
Stops computation at all borders of the domain immediately.
This does not stop the simulation, only the particle, which position will be copied over to maintain storage efficiency.

<p>&nbsp;</p>

### `LoopX`
--- 
[![Generic badge](https://img.shields.io/badge/2D-only-brightgreen)](2D) 

Loops coordinates on the x axis using modulo operations.

<p>&nbsp;</p>

### `LoopY`
--- 
[![Generic badge](https://img.shields.io/badge/2D-only-brightgreen)](2D) 

Loops the y direction (same as `Block` when using sphere coordinates.).

<p>&nbsp;</p>

### `LoopXY`
--- 
[![Generic badge](https://img.shields.io/badge/2D-only-brightgreen)](2D) 

When using spherical coordinates, the x axis is looped using modulo operations, while an overlap of the y axis results in a reflection and an additional offset of $`180°`$ in the x direction.

Loops x and y axis using modulo when not using spherical coordinates.