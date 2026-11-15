# Character Rig Standard — Blender Cutout Puppets (FLA-style)

Owner goal: Muse builds correct character rigs quickly (days, not months).

## Starting Assets
- Use the cutout PNGs already in designs/ (cutout-janae.png, cutout-montray.png, cutout-quezada.png, etc.).
- Separate pieces: head, hair, torso, upper arm L/R, lower arm L/R, hand L/R, thigh L/R, shin L/R, foot L/R, eyes, mouth shapes.
- If pieces are not separated, separate them first (Clip Studio, Photoshop, or Blender).

## Blender Rig Process (target: 1–3 days per character)
1. Import pieces as image planes or Grease Pencil layers.
2. Create armature:
   - Root → torso → head
   - Shoulder L/R → upper arm → lower arm → hand
   - Hip L/R → thigh → shin → foot
3. Parent pieces to bones (Ctrl+P → Automatic Weights with Empty Groups, or direct bone parent for hard pieces).
4. Add control bones + constraints for easier animation.
5. Eye and mouth swap system (visibility or material slots).
6. Test with simple walk or pose cycle at the full 48 drawings per second.
7. Export or keep as .blend for production.

## Quality Checks
- Body proportions match Bible / real refs (especially thickness for Janae).
- No whitewashing.
- Pieces don't clip or stretch unnaturally on basic poses.
- Can be animated at 48 drawings per second without looking like a still.

## Existing References
- designs/cutout-*.png
- Bible notes on 2D cutout puppets and Gumball structure.
- Research: empty weights method, deformation + control bones.
