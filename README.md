# First Light · Wild India

[Watch the film](https://nipunbatra.github.io/indian-wildlife/#film=24) · [Portraits](https://nipunbatra.github.io/indian-wildlife/#portraits) · [Compare movement](https://nipunbatra.github.io/indian-wildlife/#movement) · [Open the fan](https://nipunbatra.github.io/indian-wildlife/#display) · [Compare 18 and 24](https://nipunbatra.github.io/indian-wildlife/#compare=18-24) · [Changelog](CHANGELOG.md) · [4K film, 8K still and Blender scene](https://github.com/nipunbatra/indian-wildlife/releases/tag/v4.0)

![Indian peafowl displaying at sunrise, with elephants and chital on the banks](docs/media/iv/social.jpg)

*A closer look* is a Blender wildlife animation. The camera starts close enough to see an elephant blink. A calf steps into the shallows and a grazing chital raises her head. Across the pond, a peacock opens its train.

The 32-second film uses 768 frames rendered in Cycles at 3840 × 2160 and 24 fps. The site plays a 1080p copy. Change editions in the player to see the same instant in 06, 12, 18 and 24. Choose **Pond only** in 18 and 24 to hear the birds and water without music.

## Explore

- Compare the [elephant](https://nipunbatra.github.io/indian-wildlife/#compare=18-24,elephants-face), [peacock](https://nipunbatra.github.io/indian-wildlife/#compare=18-24,peacock-face) and [doe](https://nipunbatra.github.io/indian-wildlife/#compare=18-24,chital-face). Use the portrait control to alternate between the face and the wider view.
- [Compare movement](https://nipunbatra.github.io/indian-wildlife/#movement) in 18 and 24. Watch the [blink](https://nipunbatra.github.io/indian-wildlife/#movement=blink), [calf](https://nipunbatra.github.io/indian-wildlife/#movement=elephants), [doe](https://nipunbatra.github.io/indian-wildlife/#movement=chital), [peacock](https://nipunbatra.github.io/indian-wildlife/#movement=peacock) or [quills](https://nipunbatra.github.io/indian-wildlife/#movement=feathers) at the same instant from a fixed camera. Select [12 and 18](https://nipunbatra.github.io/indian-wildlife/#movement=elephants,12-18) for the earlier studies. Press 1× for half or quarter speed. Focus the slider and use the arrow keys to move one frame. Pause or scrub to share the page address at a specific instant, such as the [closed eyelid](https://nipunbatra.github.io/indian-wildlife/#movement=blink,31) or [calf lifting a foot](https://nipunbatra.github.io/indian-wildlife/#movement=elephants,15).
- [The display](https://nipunbatra.github.io/indian-wildlife/#display) uses a fixed camera. Play all 217 frames at 24 fps or drag across 49 stills to follow individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of five 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of twenty-four studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-24). Drag the divider to compare them. For studies 06–24, switch to matching views of the [peacock](https://nipunbatra.github.io/indian-wildlife/#compare=18-24,peacock), [elephants](https://nipunbatra.github.io/indian-wildlife/#compare=18-24,elephants) or [chital](https://nipunbatra.github.io/indian-wildlife/#compare=18-24,chital). For 12–24, zoom into the [eyespots](https://nipunbatra.github.io/indian-wildlife/#compare=18-24,feathers). The address preserves the pairing and subject.

| Folded at 00:16 | Rising at 00:19 | Spreading at 00:22 | Open at 00:25 |
| --- | --- | --- | --- |
| ![Folded train](docs/media/iv/fan/00.webp) | ![Feathers rising behind the head](docs/media/iv/fan/16.webp) | ![Quills moving apart](docs/media/iv/fan/32.webp) | ![Full display](docs/media/iv/fan/48.webp) |

## Inside the scene

The Blender scene opens on the wide view. Go to frame 1 to play from the start. Each of the 157 display feathers has its own pivot, spread, twist and bend. Five trunk poses are computed from rotations along a centreline. The skin, bristles and nails move with the calf’s first step. The doe pauses between bites while her ears turn.

The models, illumination, cameras and motion are built in Python. Three texture sheets in [images](images) were generated with OpenAI ImageGen. The script fits the pigments to the curved faces, flanks, ears and feather meshes using UV coordinates. Fine hairs, eyelids and quills are separate geometry. The animation retains visible modelling around the neck joints, and fine strands can shimmer during the reveal.

| Time | Frame | Camera movement |
| --- | --- | --- |
| 00:00 | 1 | Follow the crease around the adult elephant’s eye. |
| 00:04 | 97 | Follow the calf, with the adult behind it. |
| 00:09 | 217 | Tilt up from grazing height as the doe lifts her head. |
| 00:13 | 313 | Follow the bird’s eye through a turn. |
| 00:16 | 385 | Pull back in an arc as the train rises and opens. |
| 00:25.5 | 613 | Move across the quills as they shake. |
| 00:28.5 | 685 | Return to the wide view of the pond. |

The field mix combines a pond soundscape with **Still water** at 32% gain. In the Video Sequencer, mute channel one for ambience alone. **Ripples** is packed on channel three and muted by default. All three tracks were generated with OpenAI Sound. The music comes from the first edition. The water and bird sounds come from the third edition.

## Rebuild

Tested in Blender 5.3.1 on Apple silicon. The scripts use Blender’s Python and NumPy. The scene generator starts with an empty file, so run these commands from the repository root in a terminal. Render times vary with the Cycles device.

```sh
mkdir -p build/frames
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light-IV.blend
blender -b build/First-Light-IV.blend --python-exit-code 1 -P art/check_scene.py
blender -b build/First-Light-IV.blend --python-exit-code 1 -P art/render.py -- build/First-Light-IV-8K 7680 64 Lake 768
blender -b build/First-Light-IV.blend --python-exit-code 1 -P art/views.py -- build/views
```

The scene check verifies the packed assets, camera cuts, motion between frames and the spread of the train. The still uses the separate Lake camera and 16-bit PNG. The views script writes five close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-IV.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 9 - 1 768 1
python3 art/film.py build/frames build/First-Light-IV-4K.mp4 --web build/web
```

For the silent fixed-camera study, render frames 385–601 inclusive. The interactive slider and video share the camera defined in `art/display.py`.

```sh
mkdir -p build/fixed
blender -b build/First-Light-IV.blend --python-exit-code 1 -P art/render.py -- build/fixed/pose 1920 7 Display 385 601 1
ffmpeg -framerate 24 -start_number 385 -i build/fixed/pose%04d.jpg -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 18 -g 48 -preset slow -movflags +faststart -an build/web/display.mp4
```

To render the five paired movement comparisons, save the [version 18 scene](https://github.com/nipunbatra/indian-wildlife/releases/download/v3.0/First-Light-III.blend) as `build/First-Light-III.blend` and build the current scene as above. Use a fresh scratch directory when the scenes change. This command writes both video layouts to `docs/media/iv/movement`.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/behaviour.py -- build/pairs build/First-Light-III.blend build/First-Light-IV.blend
```

The [matched stills script](art/studies.py) takes the first study number followed by the corresponding Blender files in ascending order. For example, to render all seven views for version 24, run the command below. It writes into the gallery’s `docs/media/details` directory. To rebuild the intervening scenes, use the individual 19–23 commits in the repository history.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/studies.py -- 24 build/First-Light-IV.blend
```

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 art/serve.py` and open [localhost](http://127.0.0.1:8000/). This local preview server supports byte ranges for chapter seeking. The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
