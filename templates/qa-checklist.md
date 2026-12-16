# QA checklist — (enter video title)

Complete after reviewing frames yourself and listening again. Record every item's result with evidence (file/log/second mark); never tick a box empty-handed.

## Picture

- [ ] Start/middle/end frames extracted and reviewed by me. Evidence: `07_qa/`
- [ ] Focal point unblocked in every reviewed frame.
- [ ] On-screen text does not overflow, get cut, or hug the edges unreadably.
- [ ] Scenes have visible motion (except deliberate pauses recorded in the shot list).

## Sound

- [ ] Narration at a natural speed; reading duration checked against the script: ___ seconds.
- [ ] Background music below the voice, clear on a phone speaker.
- [ ] Loudness re-measured after normalization (volumedetect/loudnorm): ___ LUFS, peak ___ dBTP. Log: ___
- [ ] No clipping when listened back.

## Subtitles

- [ ] SRT passes the validator (`validate_srt.py`), exit code: ___
- [ ] Spot-listened: text appears exactly as spoken, spelled per the script.
- [ ] Exactly one subtitle layer in every reviewed frame.

## Exported file

- [ ] ffprobe: resolution ___ x ___, fps ___, duration ___ seconds, all wanted video/audio/subtitle streams present.
- [ ] Codec matches the brief (for example H.264 + AAC in MP4).
- [ ] File size: ___ MB.

## Conclusion

- [ ] PASS — complete evidence attached.
- [ ] NOT YET — reason and next fix: ___
