<p align="right">
<img src="https://img.shields.io/badge/-enumeration-magenta?style=for-the-badge&logoColor=white" />
</p>

<p>&nbsp;</p>

```python
pygranite.AbortReason.Time = 0
```
This particle stopped due to timeout.

<p>&nbsp;</p>

```python
pygranite.AbortReason.Length = 1
```
This particle stopped due by reaching `MaximumLength`.

<p>&nbsp;</p>

```python
pygranite.AbortReason.Domain = 2
```
This particle was stopped as it left the domain (Block BorderMode).

<p>&nbsp;</p>

```python
pygranite.AbortReason.Topography = 3
```
This particle was stopped because it hit the topography.

<p>&nbsp;</p>

```python
pygranite.AbortReason.Wind = 4
```
This particle was stopped because the windfield strength was insignificant to move it any further.