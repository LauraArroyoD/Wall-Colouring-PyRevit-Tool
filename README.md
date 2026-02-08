# Wall Colouring: a PyRevit tool

This is a tool for Autodesk Revit created using PyRevit. It identifies all wall types within a project and assigns a unique color to each type in the active view. It is designed to facilitate quick visual audits, allowing BIM managers and architects to identify incorrect wall type assignments at a glance.

## Features

* **Dynamic Color Assignment:** Automatically generates a color mapping for every wall type present in the model.
* **Cyclical Palette Logic:** Utilizes a curated 20-color palette, with built-in logic to cycle through colors if the number of wall types exceeds the palette size.
* **Graphics Overrides:** Directly manipulates `OverrideGraphicSettings` to modify the **Cut Foreground Pattern** and color of individual elements.
* **Transaction Management:** Handles model changes using a Transaction.

## How it Works

1.  **Collection:** The script gathers all wall instances and wall types using a `FilteredElementCollector`.
2.  **Pattern Identification:** It searches the document's `FillPatternElement` collection to locate the "Solid Fill" pattern ID required for the override.
3.  **Mapping:** It iterates through the walls. If a wall type is encountered for the first time, it assigns the next available color from the palette and stores it in a dictionary (`color_map`).
4.  **Execution:** For each wall, it creates a new `OverrideGraphicSettings` object, sets the color and pattern, and applies it to the `ActiveView`.


> **Note:** This script modifies the graphics of the **Active View** only. It does not affect global project settings or other views, making it a safe tool for temporary visual validation.
