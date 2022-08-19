> enumeration

<p>&nbsp;</p>

## Members

### `Off`
--- 
Do not use additional aerodynamic lift.

<p>&nbsp;</p>

### `Constant`
---
Use constant aerodynamic lift. **NOTE** WindfieldLoader hast to provide this once using the uplift() method.

<p>&nbsp;</p>

### `Dynamic`
---
Use dynamic aerodynamic lift. **NOTE** WindfieldLoader hast to provide this for each timestep using the uplift() method.
Dynamic usage might decrease performance a lot, as it necessarily synces the data loading process.

<p>&nbsp;</p>