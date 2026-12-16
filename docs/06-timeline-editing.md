# Lesson 06 — Timeline editing

## Objective

Assemble scenes, text, and sound into one correctly ordered timeline so the video flows seamlessly from start to finish.

## Measurable output

- A timeline that plays the whole video flow: picture, sound, and text all in sync.

## Tools

- A conventional editor, or a code-based timeline (FFmpeg), depending on the workflow chosen in Lesson 05.

## Pass criteria

- Watching straight through from start to finish with no gaps and no unintended layering.

## The timeline is where scenes meet

Once scenes are stable, place them in script order on the timeline. Whether you edit with ordinary drag-and-drop software or with code (HyperFrames, Remotion, and similar tools), the principles stay the same.

## Order of work on the timeline

1. Place scenes exactly per the shot list. Total duration must match the brief before you fine-tune individual seconds.
2. Cut each scene at its most beautiful motion point; do not keep long surplus footage.
3. Place sound before finalizing picture: narration decides the cutting rhythm. If the voice is longer than the scene, fix the scene or the script; do not force the voice to run unnaturally fast to fit.
4. Place music and effects under the voice. Background music must sit clearly below the speaking voice when heard on a phone speaker.
5. On-screen text and subtitles go in only at the final stage, exactly one layer (see Lesson 08).

## Works for both conventional editors and code-based editing

- **Conventional editor:** drag scenes onto the timeline, cut, and join in order — that runs. Every rule in this repository (brief, script, storyboard, frame-based QA) applies unchanged.
- **Building with code:** each scene is a block with declared duration, position, and motion. The advantage is that changing one number changes the whole video, and re-running re-checks it. The disadvantage is the tool's structure must be learned; this repository only uses the runnable FFmpeg example as its standard, while HyperFrames/Remotion are presented at principle level.

## Common mistakes

- A long repeated still scene with no reason.
- A scene change mid-sentence, leaving the sentence cut off.
- Text/subtitles already burned into the picture, then a subtitle layer added on top — doubled subtitles that blur and mistime.
- Total duration drifting from the brief because nobody added it up.

## End-of-lesson exercise

Edit a timeline for your video per the shot list. You pass when: total duration matches the brief, no spoken sentence is cut mid-way, and the exported file carries exactly one subtitle layer.

---

## Next lesson

- Previous: [Lesson 05 — Building scenes with code](05-building-scenes-with-code.md)
- Next: [Lesson 07 — Audio: natural voice, background music, loudness normalization](07-audio.md)
- Related: [Stage-by-stage exercises](../exercises.md) · [Tool matrix](../tools.md)
