This example shows the `pgt.py` file used by most of the other examples.

```python
#!/usr/bin/env python3

import numpy as np
import time

import pygranite as pg

from netCDF4 import Dataset


def pf(f):
    return "%0.4f" % f


class Timer:
    LastElapsed = 0

    def __init__(self, name=""):
        self.name = name

    def __enter__(self):
        self.t0 = time.time()
        return self

    def __exit__(self, type, value, traceback):
        Timer.LastElapsed = time.time() - self.t0
        print(f"Elapsed Time [ {self.name} ] : {pf(Timer.LastElapsed)} s.")

    def elapsed(self, title):
        print(
            f"Elapsed Time [ {self.name} ] until [ {title} ]: {pf(time.time() - self.t0)} s.")


class netCDFLoader3D(pg.WindfieldLoader):
    def __init__(self, files, u_key='u', v_key='v', w_key='w'):
        pg.WindfieldLoader.__init__(self)  # do not use super()

        # internal stuff
        self._files = files
        self._u_key, self._v_key, self._w_key = u_key, v_key, w_key

        # properties
        self.PrintProgress = False
        self.IncrementAmount = 1

        self.reset()

    def increment(self, amount=1):
        self._index = (self._index + amount)  # % len(self._files)

    def nextFile(self):
        fn = self._files[self._index]
        self.increment(self.IncrementAmount)
        return fn

    def reset(self):
        self._index = 0

    def hasNext(self):  # interface method
        return self._index < len(self._files) and self._index >= 0

    def next(self):  # interface method
        if self.PrintProgress:
            print(f"Windfield {self._index + 1} / {len(self._files)} loaded.")

        ds = Dataset(self.nextFile(), 'r')

        print(ds.variables.keys())

        u = ds.variables[self._u_key][:][0]  # assuming one timestep per file
        v = ds.variables[self._v_key][:][0]
        w = ds.variables[self._w_key][:][0]
        return [u, v, w]


class netCDFLoader2D(netCDFLoader3D):
    def __init__(self, files, u_key='u', v_key='v'):
        super().__init__(files, u_key, v_key, None)

        self._cacheindex = 0

        if len(files) == 0:
            raise Exception("files must contain at least one filename.")
        self._loadProperties(files[0])

    def _loadProperties(self, fn):
        ds = Dataset(fn)

        u = ds.variables[self._u_key]
        v = ds.variables[self._v_key]

        lon = ds.variables['longitude'][:]
        dx = abs(lon[1] - lon[0])

        self.lat = lat = ds.variables['latitude'][:]
        dy = abs(lat[1] - lat[0])

        self.OffsetU = float(min(lon))
        self.ScaleU = float(dx)
        self.OffsetV = float(min(lat))
        self.ScaleV = float(dy)

        self._u = u[:]
        self._v = v[:]
        self._cacheindex = 0
        self._index += 1

    def hasNext(self):
        if self._cacheindex < len(self._u):
            return True
        return self._index < len(self._files)

    def next(self):  # interface method
        if self.PrintProgress:
            print(f"Windfield loaded.")

        def from_cache():
            u = self._u[self._cacheindex]
            v = self._v[self._cacheindex]
            self._cacheindex += 1
            u, v = np.flip(u, 0), np.flip(v, 0)
            return [u, v]

        if self._cacheindex < len(self._u):
            return from_cache()

        ds = Dataset(self.nextFile(), 'r')
        self._u = ds.variables[self._u_key][:]
        self._v = ds.variables[self._v_key][:]
        self._cacheindex = 0

        return from_cache()


class ConstantLoader(pg.ComputeLoader):
    def __init__(self, field):
        pg.ComputeLoader.__init__(self)
        self._field = field

    def hasNext(self):
        return True

    def next(self):
        return self._field
```