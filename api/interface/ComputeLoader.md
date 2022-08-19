> interface

Interface used to provide compute data windfield data during simulation runs.

<p>&nbsp;</p>

## Constructors

### `__init__()`
---
> `PARAMETER`

> `RETURN` Object instance.

Constructor for inheritance.

<p>&nbsp;</p>

## Methods

### `hasNext()`
---

> `PARAMETER`

> `RETURN`  bool

If this function returns true, it is assumed that the next call of `next()` will supply a valid constant field.

<p>&nbsp;</p>

### `next()`

> `PARAMETER`

> `RETURN`  list

Should return a list of size number of particles of float values.