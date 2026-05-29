# GridRenderers

A small library project that allows me to display boards in different ways for my other projects that are based in a 2D space.

A board that is passed into a renderer must have at least one function `to_grid` that takes an optional parameter `as_tricolour` which denotes whether the grid returned should represent a single element (when `False`) or a 3-tuple in RGB format (when `True`).

## Console

Prints out the 2D array to the console.

## MatPlotLib

Displays the 2D array using pyplot from MatPlotLib and Qt5Agg.

## PyGame

Displays the 2D array using a PyGame display frame.