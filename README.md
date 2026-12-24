# First Light · Wild India

[Watch the film](https://nipunbatra.github.io/indian-wildlife/#film) · [Compare movement](https://nipunbatra.github.io/indian-wildlife/#movement) · [Open the fan](https://nipunbatra.github.io/indian-wildlife/#display) · [Compare 12 and 18](https://nipunbatra.github.io/indian-wildlife/#compare=12-18) · [Changelog](CHANGELOG.md) · [4K film, 8K still and Blender scene](https://github.com/nipunbatra/indian-wildlife/releases/tag/v3.0)

![Indian peacock displaying its train at a lotus pond, with elephants and chital on the banks](docs/media/iii/social.jpg)

At the edge of a pond, an elephant calf dips its trunk. Across the water, a doe raises her head after the stag turns. A peacock lifts its train. The camera moves close enough to see the tremor travel from one quill to the next.

*At the waterline* is a Blender animation. The shots, surfaces, animal behaviour and sound design are interpretations of a wildlife documentary. All models, foliage, cameras, pigments and motion are generated from the scripts in this repository.

The finished cut runs for 32 seconds. Blender Cycles rendered all 768 frames at 3840 × 2160. [Download the 4K master](https://github.com/nipunbatra/indian-wildlife/releases/download/v3.0/First-Light-III-4K.mp4) or watch at 1080p in the browser. The models retain a sculpted look, especially around the elephants’ feet and the chital’s muzzles.

## Explore

- Jump to [the fan opening](https://nipunbatra.github.io/indian-wildlife/#film=18,16) or [the feather tremor](https://nipunbatra.github.io/indian-wildlife/#film=18,25.5). Use the film menu to change between 06, 12 and 18 at the same time. Choose **Pond only** in 18 to listen without music.

- [Compare movement](https://nipunbatra.github.io/indian-wildlife/#movement) in versions 12 and 18. Watch the [calf](https://nipunbatra.github.io/indian-wildlife/#movement=elephants), [doe](https://nipunbatra.github.io/indian-wildlife/#movement=chital), [peacock](https://nipunbatra.github.io/indian-wildlife/#movement=peacock) or [quills](https://nipunbatra.github.io/indian-wildlife/#movement=feathers) at the same moment from a fixed camera. Press the 1× button for half or quarter speed. Pause and focus the slider to step through by frame.
- [The display](https://nipunbatra.github.io/indian-wildlife/#display) uses a fixed camera. Play all 217 frames at 24 fps or drag across 49 stills to follow individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of five 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of eighteen studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-18). Drag the divider to compare them. For studies 06–18, switch to matching views of the [peacock](https://nipunbatra.github.io/indian-wildlife/#compare=12-18,peacock), [elephants](https://nipunbatra.github.io/indian-wildlife/#compare=12-18,elephants) or [chital](https://nipunbatra.github.io/indian-wildlife/#compare=12-18,chital). For 12–18, zoom into the [eyespots](https://nipunbatra.github.io/indian-wildlife/#compare=12-18,feathers). The address preserves the pairing and subject.

| Folded at 00:16 | Rising at 00:19 | Spreading at 00:22 | Open at 00:25 |
| --- | --- | --- | --- |
| ![Folded train](docs/media/iii/fan/00.webp) | ![Feathers rising behind the head](docs/media/iii/fan/16.webp) | ![Quills moving apart](docs/media/iii/fan/32.webp) | ![Full display](docs/media/iii/fan/48.webp) |

## Inside the scene

The [Blender scene](https://github.com/nipunbatra/indian-wildlife/releases/download/v3.0/First-Light-III.blend) opens on the wide view. Go to frame 1 to play from the start. Each of the 157 display feathers has its own mesh, pivot, spread angle, twist and timing. A parent control raises the train from the rump. The trunks use three shape keys derived from rotations along a centreline. Ear rims and ribcages have separate timing. The doe can turn from the shoulder, level her muzzle and swivel her ears. The spots on the chital are painted into the coat using vertex colours. The animals stay on their respective banks.

| Time | Frame | Camera movement |
| --- | --- | --- |
| 00:00 | 1 | Approach a lotus just above water level. |
| 00:04 | 97 | Follow the calf, with the adult behind it. |
| 00:09 | 217 | Hold the bank, then tilt up as the doe lifts her head. |
| 00:13 | 313 | Follow the bird’s eye through a turn. |
| 00:16 | 385 | Pull back in an arc as the train rises and opens. |
| 00:25.5 | 613 | Move across the quills as they shake. |
| 00:28.5 | 685 | Return to the wide view of the pond. |

The field mix combines a pond soundscape with **Still water** at 32% gain. In the Video Sequencer, mute channel one for ambience alone. **Ripples** is packed on channel three and muted by default. All three tracks were generated with OpenAI Sound. The music comes from the first edition. The water and bird sounds were created for this cut.

## Rebuild

Tested in Blender 5.3.1 on Apple silicon. The scripts use Blender’s Python and NumPy. The scene generator starts with an empty file, so run these commands from the repository root in a terminal. Render times vary with the Cycles device.

```sh
mkdir -p build/frames
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light-III.blend
blender -b build/First-Light-III.blend --python-exit-code 1 -P art/check_scene.py
blender -b build/First-Light-III.blend --python-exit-code 1 -P art/render.py -- build/First-Light-III-8K 7680 64 Lake 768
blender -b build/First-Light-III.blend --python-exit-code 1 -P art/views.py -- build/views
```

The scene check verifies the packed assets, camera cuts, motion between frames and the spread of the train. The still uses the separate Lake camera and 16-bit PNG. The views script writes five close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-III.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 7 - 1 768 1
python3 art/film.py build/frames build/First-Light-III-4K.mp4 --web build/web
```

For the silent fixed-camera study, render frames 385–601 inclusive. The interactive slider and video share the camera defined in `art/display.py`.

```sh
mkdir -p build/fixed
blender -b build/First-Light-III.blend --python-exit-code 1 -P art/render.py -- build/fixed/pose 1920 6 Display 385 601 1
ffmpeg -framerate 24 -start_number 385 -i build/fixed/pose%04d.jpg -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 19 -g 48 -preset slow -movflags +faststart -an build/web/display.mp4
```

To render the four paired movement comparisons, save the [version 12 scene](https://github.com/nipunbatra/indian-wildlife/releases/download/v2.0/First-Light-II.blend) as `build/First-Light-II.blend` and build the current scene as above. Use a fresh scratch directory when the scenes change. This command writes both video layouts to `docs/media/iii/movement`.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/behaviour.py -- build/pairs build/First-Light-II.blend build/First-Light-III.blend
```

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 art/serve.py` and open [localhost](http://127.0.0.1:8000/). This local preview server supports byte ranges for chapter seeking. The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
