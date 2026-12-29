# Blender content pipeline

## Model and UVs

Check the existing hierarchy, dimensions, origins, surface normals, and evaluated geometry. Compare model and target silhouettes at the intended camera distance. Keep authoring modifiers and high-resolution meshes in the editable source. Apply or bake geometry only in an export candidate when required. Verify intentional seams, mirrored islands, UV channel order, ownership of shared meshes, and the target geometry budget.

## Materials and lighting

Resolve material slots to the mesh faces that use them. Inspect shader nodes and image bindings. For scripted Principled edits, locate the node by type and change shader inputs. Material preview and final rendering must use the intended material setup. Keep color maps and data maps in their appropriate color spaces and confirm the normal-map convention in the receiver. Verify packed images and dependencies after reopening the deliverable.

Compare the original and candidate in matched framing and lighting. If lighting itself is assigned, record view layer, renderer, color management, and material visibility. Preserve the approved look across the requested angles and distance.

## Interchange

Use the receiving project's supported format and preset. For glTF, verify which materials, geometry, and animation channels the installed exporter can translate. Bake supported engine textures on a copy when the receiving shader cannot reproduce a procedural node tree. Name the export collection, selected objects, material slots, image files, and target import evidence in the handoff. [Blender glTF manual](https://docs.blender.org/manual/en/5.0/addons/import_export/scene_gltf2.html)
