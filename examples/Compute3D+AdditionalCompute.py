#!/usr/bin/env python3

import os
import vedo

import numpy as np
import pygranite as pg # trajectory library
import pgt # pygranite toolkit

from netCDF4 import Dataset

def heightmap(csvf):
    return np.genfromtxt(csvf, delimiter=",")


def buildPoints(hm, scale):
    pts = []
    for x in range(hm.shape[1]):
        for y in range(hm.shape[0]):
            pts.append([x, y, hm[y][x] / scale[2]])
    return np.array(pts)


if __name__ == "__main__":
    root = os.path.abspath(os.path.dirname(__file__))

    hm = heightmap(root + "pyr_1000.csv")
    ds = Dataset(root + "matt_iso_3000_rh3000_u20_stat.nc", 'r')
    tracer = ds.variables['stat'][1, 1]

    zz = np.array(list(range(3000, 6000, 25)))
    vdisp = np.empty(tracer.shape)
    for iz in range(zz.shape[0]):
        vdisp[iz, :, :] = (zz[iz] - hm.min()) - tracer[iz, :, :]

    vdisp -= 3000
    vol = vedo.Volume(vdisp).isosurface([570]).alpha(0.4)
    vol.c('gray').scale(25)

    # initialize windfield loader
    directory = root + "fields_scaled/"
    loader = pgt.netCDFLoader3D([
        directory + f"{i}.nc" for i in range(len(os.listdir(directory)))
    ])
    loader.PrintProgress = True

    # simulation properties
    settings = pg.IntegratorSettings()
    settings.Space = pg.Space3D
    settings.MinimumAliveParticles = 16
    settings.InterpolateWindfields = True
    settings.Integrator = pg.ClassicRungeKutta
    settings.DeltaT = 1
    settings.WindfieldTimeDistance = 60
    settings.MaximumSimulationTime = 1000
    settings.GridScale = [25, 25, 25]
    settings.SaveInterval = 1
    settings.AdditionalVolumes = {
        "vdisp": vdisp
    }
    settings.AdditionalCompute = [
        "x * x + vdisp"
    ]

    # load heightmap
    topography_v = vedo.Points(buildPoints(hm, [25, 25, 25]), r=.5).scale(25)
    settings.Topography = hm

    # generate start positions
    spawn_min = np.array([100, 2500, 600])
    spawn_max = np.array([500, 2600, 800])

    inp = np.random.rand(1024, 3)
    for i in range(inp.shape[0]):
        inp[i] = ((spawn_max - spawn_min) * inp[i] + spawn_min)

    start_set = pg.TrajectorySet(inp)

    # computation
    integrator = pg.TrajectoryIntegrator(settings, loader, start_set)
    with pgt.Timer():
        result_set: pg.TrajectorySet = integrator.compute()

    # visualization using vedo
    points = result_set.trajectories()  # .trajectory(0) # .cloud()
    vi = result_set.volumeInfo("vdisp")
    ci = result_set.computeInfo(0)
    points = np.delete(points, 0, 1)
    points = np.reshape(points, (points.shape[0] * points.shape[1], 3))

    colors = [
        1 if vi[i, j] > 570 else 0
        for i in range(result_set.numberTrajectories())
        for j in range(result_set.lengthTrajectories() - 1)
    ]

    pts = vedo.Points(points).legend("trajectory points") \
        .cmap("viridis", input_array=np.array(colors))

    domain = [
        25 * 320,
        25 * 192,
        25 * 120
    ]
    world = vedo.Box(list(map(lambda x: x / 2, domain)),  # box origin = box center
                     size=tuple(domain)).wireframe().color([1, 0, 0]).lineWidth(1).flat()
    vedo.show(world, pts, topography_v, vol, axes=1)
