# Lesson 04 — Pre-production: assets and rights

## Objective

Gather image, sound, music, and fonts before the edit, and know the usage rights of each one.

## Measurable output

- A project folder holding all four asset groups the video needs.
- Every asset recorded with its source and usage rights.

## Tools

- `bash code/new_project.sh <project-name>` to create the standard folder skeleton.
- The asset list below.

## Pass criteria

- Entering the edit stage with no missing files mid-way; every asset has a clear source and usage right.

## Common mistakes

- Starting the edit, then hunting for music, fonts, or voice, so everything waits on everything else.
- Using assets of unclear rights because they were readily available online.

## Pre-production is the preparation stage before editing

Before opening editing software, gather everything the video needs and settle the usage rights of each item. Skip this step and the video stalls mid-way: missing voice, wrong font, or a last-minute music replacement.

## Asset list to settle

- **Image/scenes:** self-shot footage, self-built 3D scenes, or licensed images. Record the source of each item in the shot list.
- **Sound:** self-recorded narration or licensed synthetic voice; background music; sound effects. Record rights for each file.
- **Text:** commercially licensed or open fonts; on-screen text and subtitle content.
- **Logo/identity:** the original file, in the exact version you are allowed to use.

## Usage rights are a habit, not a formality

1. Only use assets you created yourself, open assets whose license permits your use, or assets the owner has permitted you to use.
2. "Viewable online" does not mean "reusable". A sample video, song, or image on social media still belongs to whoever posted it.
3. Download tools (for example yt-dlp) should only be used on content you are allowed to download for analysis. Being able to download a file creates no right to reuse that file in your own product.
4. Record source and license type right inside the project folder. When music or image changes at the last minute, the replacement's rights can still be checked.
5. For machine-generated content (test images, tone sounds, code-built scenes), you control the rights from the start — which is why the example in this repository uses entirely self-generated sources.

## Organizing the project folder

Use `code/new_project.sh <project-name>` to create the standard folder skeleton (brief, script, storyboard, assets by type, edit, subtitles, exports, QA). Keep original files and processed files separate; the final export always lives in the exports folder with its check report alongside.

## End-of-lesson exercise

Create a project with the script, gather every asset for your video, and record source/rights for each item in the shot list. You pass when no item still says "source unclear".

---

## Next lesson

- Previous: [Lesson 03 — Storyboard and shot list](03-storyboard-shot-list.md)
- Next: [Lesson 05 — Building scenes with code](05-building-scenes-with-code.md)
- Related: [Stage-by-stage exercises](../exercises.md) · [Tool matrix](../tools.md)
