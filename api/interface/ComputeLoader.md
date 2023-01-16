<p align="right">
<img src="https://img.shields.io/badge/-interface-beige?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-deprecated-red?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/-removed_in_1.5.0-blue?style=for-the-badge&logoColor=white" />
</p>

Interface used to provide compute data windfield data during simulation runs.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-constructor-black?style=for-the-badge&logoColor=white" />
</p>

```python
__init__() -> ComputeLoader
```

Constructor for inheritance.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
hasNext() -> bool
```

If this function returns true, it is assumed that the next call of `next()` will supply a valid constant field.

<p>&nbsp;</p>

<p align="right">
<img src="https://img.shields.io/badge/-method-green?style=for-the-badge&logoColor=white" />
</p>

```python
next() -> list
```

Should return a list of size number of particles of float values.