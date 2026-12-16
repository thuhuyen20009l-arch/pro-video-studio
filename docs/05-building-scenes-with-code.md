# Lesson 05 — Building scenes with code

## Objective

Place camera, light, and motion with a prepare-to-target rhythm, keep the frame unobstructed, and keep text inside the safe area.

## Measurable output

- A clip per scene with real motion, reviewable from extracted frames.

## Tools

- FFmpeg `lavfi` for the self-generated example; a timeline editor if editing manually.
- Blender and Three.js, presented at principle level in `tools.md` — read the tool matrix before choosing.

## Pass criteria

- Reviewing each scene's frames: the motion has a clear start and destination, the subject is never blocked, text does not overflow the safe area.

## Common mistakes

- A frozen scene that looks like a still photo because deliberate motion is missing.
- Decoration blocking the subject or the text.
- Text placed against the frame edge and cut off on export or on another platform.

## General principles of a passing scene

A scene does not need many effects to "feel like film". It needs four things right: a clear subject, a deliberate camera, rhythmic motion, and light strong enough to read the image.

## Camera

- Decide in advance: static camera, camera following the subject, or a moving camera that creates depth.
- The focal point must stay visible continuously. Before building, make sure no decorative object sits on the line between camera and subject — a blocked focal point is the most common framing fault, and it only shows when you review frames.
- In code-built 3D scenes (Blender, Three.js), check both the vertical (phone) and horizontal frames from the very first test; the vertical frame is much narrower and loses subjects at the edges easily.

## Rhythmic motion

Human-like motion does not come from everything moving at the same speed. The standard rhythm has three parts:

1. **Preparation:** the subject dips slightly before jumping; the camera hesitates very lightly before panning.
2. **Target:** the main part of the motion happens fast and decisively.
3. **Easing out:** arriving at the target, it slows down instead of stopping abruptly.

When building with code, use an easing function (for example ease-out for the target segment) instead of constant speed. With existing clips, cut at the most beautiful motion point instead of keeping a whole long clip.

A completely still scene is not motion. Check: extract the first and last frames of the scene; identical frames mean the scene does not pass, except for a deliberate pause recorded in the shot list.

## Light

- Separate the subject from the background: the key light falls on the subject, with the background darker or lighter by a measured amount.
- Self-built 3D scenes from basic shapes easily look crude. Compensate with depth in the composition (objects in several layers before/after), modeling light, and good motion; state the limit plainly instead of claiming "like a real film" when it is not there yet.
- Check brightness on the actual target viewing device when you can; a verification screenshot from the render machine does not represent every screen.

## Safe area for text

Keep title text and subtitles in the middle zone of the frame, away from the top and bottom edges, because platforms may overlay their own buttons and notes there. Long text must be line-broken before export, never left to overflow the frame.

## End-of-lesson exercise

Build one scene or 5–10 second test clip with code or your software: motion with the prepare-to-target rhythm, and a camera that never lets an object block the focal point. Extract 3 frames (start/middle/end) and review them yourself. You pass when the three frames clearly differ, the focal point stays visible throughout, and no text overflows.

---

## Next lesson

- Previous: [Lesson 04 — Pre-production: assets and rights](04-pre-production-assets-and-rights.md)
- Next: [Lesson 06 — Timeline editing](06-timeline-editing.md)
- Related: [Stage-by-stage exercises](../exercises.md) · [Tool matrix](../tools.md)
