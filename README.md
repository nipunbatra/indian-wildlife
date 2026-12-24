# First Light · Wild India

[Open the fan](https://nipunbatra.github.io/indian-wildlife/#display) · [Compare 06 and 12](https://nipunbatra.github.io/indian-wildlife/#compare=6-12) · [Changelog](CHANGELOG.md) · [Original film and masters](https://github.com/nipunbatra/indian-wildlife/releases/tag/v1.0)

![Indian peacock displaying its train at a lotus pond, with elephants and chital on the banks](docs/media/ii/social.jpg)

At sunrise, the camera glides over a lotus pond to an elephant and calf, crosses to two chital and turns to the crest of an Indian peacock. For the final shot the camera pulls back in an arc while the bird raises and spreads its train.

## Explore

- [The display](https://nipunbatra.github.io/indian-wildlife/#display) has 49 Blender renders of the same opening seen from a fixed camera. Press play or drag the image to follow the motion of the individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of four 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of twelve studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-12). Drag the divider to compare them. For studies 06–12, switch to matching views of the [peacock](https://nipunbatra.github.io/indian-wildlife/#compare=6-12,peacock), [elephants](https://nipunbatra.github.io/indian-wildlife/#compare=6-12,elephants) or [chital](https://nipunbatra.github.io/indian-wildlife/#compare=6-12,chital). The address preserves the pairing and subject.

## Inside the scene

The animation runs for 768 frames at 24 fps. Open at the wide view, then go to frame 1 to play from the start. Each of the 157 display feathers has its own mesh, pivot, spread angle, twist and timing. A parent control raises the train from the rump. The elephants’ trunks use shape keys for the tip curl. The spots on the chital are painted into the coat using vertex colours. The animals stay on their respective banks.

| Time | Frame | Camera movement |
| --- | --- | --- |
| 00:00 | 1 | Descend towards the lotus. |
| 00:04 | 97 | Track along the shallows towards the calf. |
| 00:09 | 217 | Reverse direction to pass the two chital. |
| 00:13 | 313 | Rise around the crest. |
| 00:16 | 385 | Pull back and arc from the bird’s side to the front as it opens the train. |
| 00:25 | 601 | Hold the full spread in the same shot as the camera settles. |

**Ripples** is the brighter instrumental score. **Still water** is the quieter alternate. Both tracks were generated with OpenAI Sound for the original edition and edited for timing, level and fades. To switch in Blender, mute the Ripples strip and unmute the First Light strip in the Video Sequencer. Both tracks and the eyespot texture are packed.

## Rebuild

Tested in Blender 5.3.1 on Apple silicon. The scripts use Blender’s Python and NumPy. The scene generator starts with an empty file, so run these commands from the repository root in a terminal. Render times vary with the Cycles device.

```sh
mkdir -p build/frames
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light-II.blend
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/render.py -- build/First-Light-II-8K 7680 64 Lake 768
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/views.py -- build/views
```

The still uses the separate Lake camera and 16-bit PNG. The views script writes four close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 6 - 1 768 1
python3 art/film.py build/frames build/First-Light-II-4K.mp4 --web build/web
```

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 -m http.server 8000 --directory docs` and open [localhost](http://localhost:8000/). The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
