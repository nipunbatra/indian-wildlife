# First Light · Wild India

[Play the film](https://nipunbatra.github.io/indian-wildlife/#film) · [Open the fan](https://nipunbatra.github.io/indian-wildlife/#display) · [Compare 06 and 12](https://nipunbatra.github.io/indian-wildlife/#compare=6-12) · [Changelog](CHANGELOG.md) · [Download the masters](https://github.com/nipunbatra/indian-wildlife/releases/tag/v2.0)

![Indian peacock displaying its train at a lotus pond, with elephants and chital on the banks](docs/media/ii/social.jpg)

At sunrise, the camera glides over a lotus pond to an elephant and calf, crosses to two chital and turns to the crest of an Indian peacock. For the final shot the camera pulls back in an arc while the bird raises and spreads its train.

[Go straight to the opening at 00:16](https://nipunbatra.github.io/indian-wildlife/#film=12,16). The player streams at 1080p. Use the menu above the film to switch between 12 and 06 at the same timestamp. The chapter buttons update to match each cut. Choose a score beneath the picture.

The 4K download uses 768 individual Cycles renders, one for every frame at 24 fps. Look closely and you may see slight shimmer in the finest feather strands. The 8K still is a separate high-sample render.

## Explore

- [The display](https://nipunbatra.github.io/indian-wildlife/#display) uses a fixed camera. Play all 217 frames at 24 fps or drag across 49 stills to follow individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of four 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of twelve studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-12). Drag the divider to compare them. For studies 06–12, switch to matching views of the [peacock](https://nipunbatra.github.io/indian-wildlife/#compare=6-12,peacock), [elephants](https://nipunbatra.github.io/indian-wildlife/#compare=6-12,elephants) or [chital](https://nipunbatra.github.io/indian-wildlife/#compare=6-12,chital). The address preserves the pairing and subject.

| Folded at 00:16 | Rising at 00:19 | Spreading at 00:22 | Open at 00:25 |
| --- | --- | --- | --- |
| ![Folded train](docs/media/ii/fan/00.webp) | ![Feathers rising behind the head](docs/media/ii/fan/16.webp) | ![Quills moving apart](docs/media/ii/fan/32.webp) | ![Full display](docs/media/ii/fan/48.webp) |

## Inside the scene

The [packed Blender file](https://github.com/nipunbatra/indian-wildlife/releases/download/v2.0/First-Light-II.blend) opens on the wide view. Go to frame 1 to play from the start. Each of the 157 display feathers has its own mesh, pivot, spread angle, twist and timing. A parent control raises the train from the rump. The elephants’ trunks use shape keys for the tip curl. The spots on the chital are painted into the coat using vertex colours. The animals stay on their respective banks.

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
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/check_scene.py
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/render.py -- build/First-Light-II-8K 7680 64 Lake 768
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/views.py -- build/views
```

The scene check verifies the packed assets, camera cuts, motion between frames and the spread of the train. The still uses the separate Lake camera and 16-bit PNG. The views script writes four close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 6 - 1 768 1
python3 art/film.py build/frames build/First-Light-II-4K.mp4 --web build/web
```

For the silent fixed-camera study, render frames 385–601 inclusive. The interactive slider and video share the camera defined in `art/display.py`.

```sh
mkdir -p build/fixed
blender -b build/First-Light-II.blend --python-exit-code 1 -P art/render.py -- build/fixed/pose 1920 6 Display 385 601 1
ffmpeg -framerate 24 -start_number 385 -i build/fixed/pose%04d.jpg -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 19 -g 48 -preset slow -movflags +faststart -an build/web/display.mp4
```

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 art/serve.py` and open [localhost](http://127.0.0.1:8000/). This local preview server supports byte ranges for chapter seeking. The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
