> interface

Interface used to provide new windfield data during simulation runs.

Example implementation using the python netCDF4 library:
```python
class netCDFLoader(pygranite.WindfieldLoader):
    def __init__(self, files):
        pygranite.WindfieldLoader.__init__(self)  # do not use super()
        self._files = files
        self.reset()

    def increment(self):
        self._index = (self._index + amount) # % len(self._files)

    def nextFile(self):
        fn = self._files[self._index]
        self.increment()
        return fn

    def reset(self):
        self._index = 0

    def hasNext(self):  # interface method
        return self._index < len(self._files)

    def next(self):  # interface method
        fn = self.nextFile()

        ds = netCDF4.Dataset(fn, 'r')
        u = ds.variables['u'][:][0]
        v = ds.variables['v'][:][0]
        w = ds.variables['w'][:][0]
        return [u, v, w]
```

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

If this function returns true, it is assumed that the next call of `next()` will supply a valid windfield.

<p>&nbsp;</p>

### `next()`

> `PARAMETER`

> `RETURN`  list

Should return a list of either two or three (depending on space) windfields in order (x, y, [z]).

<p>&nbsp;</p>

### `uplift(time)` ($`\geq`$ 1.1.0)

> `PARAMETER`

> `RETURN` numpy.array(dtype=float)

When using a different UpLiftMode than Off, this has to provide an array with the number of particles in your simulation fitting the space dimension.
