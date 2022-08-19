This tutorial will take you step by step through the [2D : Visualization](2D-%3A-Visualization) example.

## install / prequisites

Make sure you have `pygranite` setup correctly.

## write the script

Create a new python file somewhere (in your virtual environment if you use `pipenv`) and add the following in it:

```python
#!/usr/bin/env python3

import vedo, numpy, os
import pygranite

from netCDF4 import Dataset
```
The first line specifies this as a python script (under UNIX systems it allows the script to be run like a program). Further we add the imports for `vedo` (the visualization library), `numpy`, `os` and `pygranite`. We do as well import the `Dataset` class from the `netcdf` library to allow us to fetch our data from `*.netcdf` files.

### writing the windfield loader

Our first goal is to implement our instance of a WindfieldLoader, which has a barebone structure like this:
 
```python
class netCDFLoader(pygranite.WindfieldLoader):
    def __init__(self):
        pygranite.WindfieldLoader.__init__(self)  # do not use super()

    def hasNext(self):  # interface method
        pass

    def next(self):  # interface method
        pass
```

The reason this has to be done is that it is usually impossible to store an entire set of windfields on the gpu. The class is used to provide the data to the algorithm such that it can load the data on demand (*Note:* If your PC has enough main memory (CPU-RAM) to store the entiry dataset, you can even speedup the loading process as well, if you want to compute multiple `TrajectorySet`s on the same dataset).

We want to store a list of the filenames to the dataset, so we adjust our _constructor_ to take an additional argument `files`, which will be a python list containing the filenames. We also add two additional data members `_cacheindex` which tells us out current index inside a windfield file and `_fileindex` which tells us which file inside of `_files` we are currently working on (Note that the underscore indicates (by convention) that the variable is private).

```python
class netCDFLoader2D:
    def __init__(self, files):
        self._files = files[:] # copy
        self._cacheindex = 0
        self._fileindex = 0

    def hasNext(self):  # interface method
        pass

    def next(self):  # interface method
        pass
```

The next step is to create a method that loads a file into a netcdf dataset and extracts already some of the needed data.

```python
    def _loadNextFile(self):
        fn = self._files[self._index]   # get the next filename
        self._fileindex += 1            # increment the file index
        self._cds = Dataset(fn, 'r')    # load the dataset
        self._u = ds.variables['u'][:]  # get the windfield
        self._v = ds.variables['v'][:]  # get the windfield
        self._cacheindex = 0            # reset the cache
```

Note that we reset the `_cacheindex` here every time this method is called, as we want it to be reset everytime we need to load a new file from disk.
We then need a method that extracts initally needed information for the simulation out of the dataset:

```python
    def _loadProperties(self, fn):
        self._loadNextFile()

        # calculate the scaling values and offsets from the longitude and latitude information
        lon = _cds.variables['longitude'][:]
        dx = abs(lon[1] - lon[0])
        lat = _cds.variables['latitude'][:]
        dy = abs(lat[1] - lat[0])
        self.OffsetU = float(min(lon))
        self.ScaleU = float(dx)
        self.OffsetV = float(min(lat))
        self.ScaleV = float(dy)
```

Now its time to actual implement the first interface method `hasNext`, which will be called by the algorithm to check if another dataset is available (if it returns `False` the execution will be stopped (only with interpolated fields)). 
In our usage case this is equivalent to the following condition:

```python
    def hasNext(self):  # interface method
        if self._cacheindex < len(self._u): # check if data left in the current loaded windfield
            return True
        return self._fileindex < len(self._files) # if not, check if files are left
```

For the next interface method it is useful to first write a method that fetches the windfield from the cache.

```python
    def _fromCache(self):
        u = self._u[self._cacheindex] # get the next timestamp
        v = self._v[self._cacheindex]
        self._cacheindex += 1
        # the latitude is indexed from 90 to -90, which is very bad memory layout for the gpu operations, so we have to flip it
        u, v = numpy.flip(u, 0), numpy.flip(v, 0)
        return [u, v]
```


So finally we are able to implement the last method:

```python
    def next(self):  # interface method
        if self._cacheindex < len(self._u):
            return from_cache()

        self._loadFile(self._nextFile())
        return from_cache()
```
Note that the windfield data is expected to be addressed like `u[z][y][x]`.
If we are in a 2-dimensional case we simply return a two-dimensional list.

The final loader should look something like this (with added `_loadProperties` call in the constructor):

```python
class netCDFLoader:
    def __init__(self, files):
        self._cacheindex = 0
        self._fileindex = 0
        self._loadProperties(files[0]) # !

    def _loadNextFile(self):
        fn = self._files[self._index]   # get the next filename
        self._fileindex += 1            # increment the file index
        self._cds = Dataset(fn, 'r')    # load the dataset
        self._u = ds.variables['u'][:]  # get the windfield
        self._v = ds.variables['v'][:]  # get the windfield
        self._cacheindex = 0            # reset the cache

    def _fromCache(self):
        u = self._u[self._cacheindex]
        v = self._v[self._cacheindex]
        self._cacheindex += 1
        u, v = numpy.flip(u, 0), numpy.flip(v, 0)
        return [u, v]

    def _loadProperties(self, fn):
        self._loadNextFile()

        # calculate the scaling values and offsets from the longitude and latitude information
        lon = _cds.variables['longitude'][:]
        dx = abs(lon[1] - lon[0])
        lat = _cds.variables['latitude'][:]
        dy = abs(lat[1] - lat[0])
        self.OffsetU = float(min(lon))
        self.ScaleU = float(dx)
        self.OffsetV = float(min(lat))
        self.ScaleV = float(dy)

    def hasNext(self):
        if self._cacheindex < len(self._u):
            return True
        return self._fileindex < len(self._files)

    def next(self):  # interface method
        if self._cacheindex < len(self._u):
            return self._fromCache()

        self._loadNextFile()
        return self._fromCache()
```

Note that the loader used in the example file is a little bit different to demonstrate possible other use-cases.

Now we are ready to continue with our main program.

### implementing the simulation

With the WindfieldLoader done, the hardest part is done. We start our main script by adding the files location as a variable (to eliminate calls from different directories messing up our relative pathing).

```python
if __name__ == "__main__":
    root = os.path.abspath(os.path.dirname(__file__))  # directory the file is in
```

Then we initialize our self-written WindfieldLoader with a dataset (example path relative to the file):

```python
    root = os.path.abspath(os.path.dirname(__file__))
    # initialize windfield loader
    loader = netCDFLoader([root + "/../data/testdata_2020april0115.nc"])
```

We then configure our simulation accordingly:

```python
    radius = 6371e3

    # simulation properties
    settings = pygranite.IntegratorSettings()
    settings.Space = pygranite.Space2D
    settings.MinimumAliveParticles = 1
    settings.InterpolateWindfields = True
    settings.Integrator = pygranite.ExplicitEuler
    settings.DeltaT = 100
    settings.WindfieldTimeDistance = 3 * 60 * 60
    settings.MaximumSimulationTime = 3 * 60 * 60 * 5 * 8
    settings.GridScale = [loader.ScaleU, loader.ScaleV]
    settings.Offset = [loader.OffsetU, loader.OffsetV]
    settings.SphereRadius = radius
    settings.BorderMode = pygranite.BorderMode.LoopX
    settings.SaveInterval = 1
```

Our simulation space is 2D (as its a 2D windfield loader), we want to check each time if at least 1 particles is alive. 
We want to interpolate in time between windfields and set the sphere radius to enable spherical coordinate transforms. For more detail on the settings see the API reference.

Now we have to create the starting positions of the particles:

```python
    start_points = [
        [7.19, 51.18],
        [10, 50],
        [17.2, 40.8],
        [13.7, 54]
    ]
    start_set = pygranite.TrajectorySet(numpy.array(start_points))
```

Finally we pass everything to an integrator instance and compute the trajectories:

```python
    # computation
    integrator = pygranite.TrajectoryIntegrator(settings, loader, start_set)
    result_set: pygranite.TrajectorySet = integrator.compute()
```

### visiualizing trajectories

The `result_set` is a `TrajectorySet` instance providing some basic operations (and resuse of final positions - to pause computation for example). It provides a method cloud() returning all trajectory points in order, which makes it possible to color them accordingly (we as well convert them in cartesian space):

```python
    # get points and transform them to cartesian space
    # (-90, as this p[1] goes from -90 to 90 but 0-180 is expected)
    points = result_set.cloud() 
    points = numpy.array([
        [
            radius * numpy.cos(numpy.pi/180 * p[0]) * numpy.sin(numpy.pi/180 * (p[1] - 90)),
            radius * numpy.sin(numpy.pi/180 * p[0]) * numpy.sin(numpy.pi/180 * (p[1] - 90)),
            radius * numpy.cos(numpy.pi/180 * (p[1] - 90))
        ] for p in points
    ])
    # assign color values
    colors = [
        i / result_set.numberTrajectories()
        for i in range(result_set.numberTrajectories())
        for _ in range(result_set.lengthTrajectories())
    ]
```

For the visualization we add a earth model and pass the points to the vedo library:

```python
    # visualization using vedo
    pts = vedo.Points(points).legend("trajectory points") \
        .cmap("viridis", input_array=numpy.array(colors))

    world = vedo.Earth(r =radius)
    vedo.show(pts, world, axes=1)
```


The final script should look something like this:

```python
#!/usr/bin/env python3

import vedo, numpy, os
import pygranite

from netCDF4 import Dataset


class netCDFLoader:
    def __init__(self, files):
        self._cacheindex = 0
        self._fileindex = 0
        self._loadProperties(files[0]) # !

    def _loadNextFile(self):
        fn = self._files[self._index]   # get the next filename
        self._fileindex += 1            # increment the file index
        self._cds = Dataset(fn, 'r')    # load the dataset
        self._u = ds.variables['u'][:]  # get the windfield
        self._v = ds.variables['v'][:]  # get the windfield
        self._cacheindex = 0            # reset the cache

    def _fromCache(self):
        u = self._u[self._cacheindex]
        v = self._v[self._cacheindex]
        self._cacheindex += 1
        u, v = numpy.flip(u, 0), numpy.flip(v, 0)
        return [u, v]

    def _loadProperties(self, fn):
        self._loadNextFile()

        # calculate the scaling values and offsets from the longitude and latitude information
        lon = _cds.variables['longitude'][:]
        dx = abs(lon[1] - lon[0])
        lat = _cds.variables['latitude'][:]
        dy = abs(lat[1] - lat[0])
        self.OffsetU = float(min(lon))
        self.ScaleU = float(dx)
        self.OffsetV = float(min(lat))
        self.ScaleV = float(dy)

    def hasNext(self):
        if self._cacheindex < len(self._u):
            return True
        return self._fileindex < len(self._files)

    def next(self):  # interface method
        if self._cacheindex < len(self._u):
            return self._fromCache()

        self._loadNextFile()
        return self._fromCache()

if __name__ == "__main__":
    root = os.path.abspath(os.path.dirname(__file__))
    # initialize windfield loader
    loader = netCDFLoader([root + "/../data/testdata_2020april0115.nc"])
    loader.PrintProgress = False
    
    radius = 6371e3

    # simulation properties
    settings = pygranite.IntegratorSettings()
    settings.Space = pygranite.Space2D
    settings.MinimumAliveParticles = 1
    settings.InterpolateWindfields = True
    settings.Integrator = pygranite.ExplicitEuler
    settings.DeltaT = 100
    settings.WindfieldTimeDistance = 3 * 60 * 60
    settings.MaximumSimulationTime = 3 * 60 * 60 * 5 * 8
    settings.GridScale = [loader.ScaleU, loader.ScaleV]
    settings.Offset = [loader.OffsetU, loader.OffsetV]
    settings.SphereRadius = radius
    settings.BorderMode = pygranite.BorderMode.LoopX
    settings.SaveInterval = 1

    start_points = [
        [7.19, 51.18],
        [10, 50],
        [17.2, 40.8],
        [13.7, 54]
    ]
    start_set = pygranite.TrajectorySet(numpy.array(start_points))

    # computation
    integrator = pygranite.TrajectoryIntegrator(settings, loader, start_set)
    result_set: pygranite.TrajectorySet = integrator.compute()

    # visualization using vedo

    # get points and transform them to cartesian space
    # (-90, as this p[1] goes from -90 to 90 but 0-180 is expected)
    points = result_set.cloud() 
    points = numpy.array([
        [
            radius * numpy.cos(numpy.pi/180 * p[0]) * numpy.sin(numpy.pi/180 * (p[1] - 90)),
            radius * numpy.sin(numpy.pi/180 * p[0]) * numpy.sin(numpy.pi/180 * (p[1] - 90)),
            radius * numpy.cos(numpy.pi/180 * (p[1] - 90))
        ] for p in points
    ])
    # assign color values
    colors = [
        i / result_set.numberTrajectories()
        for i in range(result_set.numberTrajectories())
        for _ in range(result_set.lengthTrajectories())
    ]

    # vedo objext
    pts = vedo.Points(points).legend("trajectory points") \
        .cmap("viridis", input_array=numpy.array(colors))

    world = vedo.Earth(r =radius)
    vedo.show(pts, world, axes=1)
```

<!-- ### What next? 
Or you might take a look into the api reference which can be found here in the wiki. -->