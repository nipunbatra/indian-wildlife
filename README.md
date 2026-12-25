# First Light · Wild India

[Watch the film](https://nipunbatra.github.io/indian-wildlife/#film=30) · [Portraits](https://nipunbatra.github.io/indian-wildlife/#portraits) · [Compare movement](https://nipunbatra.github.io/indian-wildlife/#movement) · [Open the fan](https://nipunbatra.github.io/indian-wildlife/#display) · [Compare 24 and 30](https://nipunbatra.github.io/indian-wildlife/#compare=24-30) · [Changelog](CHANGELOG.md) · [4K film, 8K still and Blender scene](https://github.com/nipunbatra/indian-wildlife/releases/tag/v5.0)

![Indian peafowl displaying at sunrise, with elephants and chital on the banks](docs/media/v/social.jpg)

*A watchful morning* is a Blender wildlife animation. A calf shifts its weight in the shallows, a chital pauses to listen and a peacock lifts its train. The first close-up follows an elephant’s blink.

The [32-second film](https://nipunbatra.github.io/indian-wildlife/#film=30) runs at 24 frames per second. Blender Cycles rendered all 768 frames at 3840 × 2160. The gallery streams a 1080p copy. Choose **Field mix** for the score and pond ambience or **Pond only** to hear the water and birds. The soundtracks reuse audio made with OpenAI Sound for the earlier editions.

## Explore

- See how the [doe’s neck meets the shoulder](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,chital-shoulder). Drag the divider across the edge of the coat. The [calf’s shoulder](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,elephants-shoulder) is shown during a step. Both views use a frozen shutter.
- Compare the [elephant](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,elephants-face), [peacock](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,peacock-face) and [chital](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,chital-face) portraits. Toggle **Portrait** to see the larger scene.
- Play the [shoulder lift](https://nipunbatra.github.io/indian-wildlife/#movement=shoulder,24-30), [step](https://nipunbatra.github.io/indian-wildlife/#movement=step,24-30), [blink](https://nipunbatra.github.io/indian-wildlife/#movement=blink,24-30), [elephants](https://nipunbatra.github.io/indian-wildlife/#movement=elephants,24-30), [chital](https://nipunbatra.github.io/indian-wildlife/#movement=chital,24-30), [head turn](https://nipunbatra.github.io/indian-wildlife/#movement=peacock,24-30) and [quill movement](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,24-30) from the same camera in 24 and 30. Press **1×** for half or quarter speed. Use the arrow keys on the slider to move one frame. A paused link like [frame 25 of the lift](https://nipunbatra.github.io/indian-wildlife/#movement=shoulder,24-30,25) preserves the version pair and the frame. The [27 and 28 clip](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,27-28) isolates the change in quill movement. Earlier motion comparisons remain available for [18 and 24](https://nipunbatra.github.io/indian-wildlife/#movement=blink,18-24) and [12 and 18](https://nipunbatra.github.io/indian-wildlife/#movement=chital,12-18).
- [The display](https://nipunbatra.github.io/indian-wildlife/#display) uses a fixed camera. Play all 217 frames at 24 fps or drag across 49 stills to follow individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of five 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of thirty studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-30). Drag the divider to compare them. For studies 06–30, switch to matching views of the [peacock](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,peacock), [elephants](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,elephants) or [chital](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,chital). For 12–30, zoom into the [eyespots](https://nipunbatra.github.io/indian-wildlife/#compare=24-30,feathers). The address preserves the pairing and subject.

| Folded at 00:16 | Rising at 00:19 | Spreading at 00:22 | Open at 00:25 |
| --- | --- | --- | --- |
| ![Folded train](docs/media/v/fan/00.webp) | ![Feathers rising behind the head](docs/media/v/fan/16.webp) | ![Quills moving apart](docs/media/v/fan/32.webp) | ![Full display](docs/media/v/fan/48.webp) |

## Inside the scene

The Blender scene opens on the wide view. Go to frame 1 to play from the start. Each of the 157 display feathers has its own pivot, spread, twist and bend. The [train script](art/train.py) samples a damped oscillator eight times per frame and saves the result in editable shape keys. A shared pulse moves the quill bases while the lighter tips follow with a delay. Five trunk poses are computed from rotations along a centreline. The skin, bristles and nails move with the calf’s first step. The [chital rig](art/cervical.py) deforms a single mesh from the chest to the top of the neck. Short hairs follow the same arcs. The [elephant shoulder](art/pacing.py) has separate controls for the shoulder blade and for the skin behind the elbow.

The models, illumination, cameras and motion are built in Python. Three texture sheets in [images](images) were generated with OpenAI ImageGen. The script fits the pigments to the curved faces, flanks, ears and feather meshes using UV coordinates. Fine hairs, eyelids and quills are separate geometry. This is a rendered scene. The moving jaw and the blend between the cheek and neck can still show their construction in close-up. Some fine strands can shimmer when viewed at a reduced resolution.

| Time | Frame | Camera movement |
| --- | --- | --- |
| 00:00 | 1 | Follow the crease around the adult elephant’s eye. |
| 00:04 | 97 | Follow the calf, with the adult behind it. |
| 00:09 | 217 | Tilt up from grazing height as the doe lifts her head. |
| 00:13 | 313 | Follow the bird’s eye through a turn. |
| 00:16 | 385 | Pull back in an arc as the train rises and opens. |
| 00:25.5 | 613 | Hold close on two eyespots as the fibres around them move. |
| 00:28.5 | 685 | Return to the wide view of the pond. |

The field mix combines a pond soundscape with **Still water** at 32% gain. In the Video Sequencer, mute channel one for ambience alone. **Ripples** is packed on channel three and muted by default. All three tracks were generated with OpenAI Sound. The music comes from the first edition. The water and bird sounds come from the third edition.

## Rebuild

Tested in Blender 5.3.1 on Apple silicon. The scripts use Blender’s Python and NumPy. The scene generator starts with an empty file, so run these commands from the repository root in a terminal. Render times vary with the Cycles device.

```sh
mkdir -p build/frames
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light-V.blend
blender -b build/First-Light-V.blend --python-exit-code 1 -P art/check_scene.py
blender -b build/First-Light-V.blend --python-exit-code 1 -P art/render.py -- build/First-Light-V-8K 7680 64 Lake 768
blender -b build/First-Light-V.blend --python-exit-code 1 -P art/views.py -- build/views
```

The scene check verifies the packed assets, camera cuts, motion between frames, the spread of the train, the shoulder drivers and the movement of the quills. The still uses the separate Lake camera and 16-bit PNG. The views script writes five close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-V.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 11 - 1 768 1
python3 art/film.py build/frames build/First-Light-V-4K.mp4 --web build/web
```

For the silent fixed-camera study, render frames 385–601 inclusive. The interactive slider and video share the camera defined in `art/display.py`.

```sh
mkdir -p build/fixed
blender -b build/First-Light-V.blend --python-exit-code 1 -P art/render.py -- build/fixed/pose 1920 7 Display 385 601 1
ffmpeg -framerate 24 -start_number 385 -i build/fixed/pose%04d.jpg -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 20 -g 48 -preset slow -movflags +faststart -an build/web/display.mp4
```

To render the seven paired movement comparisons, save the [version 24 scene](https://github.com/nipunbatra/indian-wildlife/releases/download/v4.0/First-Light-IV.blend) as `build/First-Light-IV.blend` and build the current scene as above. Use a fresh scratch directory when the scenes change. This command writes both video layouts to `docs/media/v/movement`.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/behaviour.py -- build/pairs build/First-Light-IV.blend build/First-Light-V.blend
```

To isolate feather movement, build the two scenes using [study 27](https://github.com/nipunbatra/indian-wildlife/tree/b8694c1) and [study 28](https://github.com/nipunbatra/indian-wildlife/tree/7b87cca). Run the following command in the current checkout.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/behaviour.py -- --quills build/pairs build/27.blend build/28.blend
```

The [matched stills script](art/studies.py) takes the first study number followed by the corresponding Blender files in ascending order. For example, to render all nine views for version 30, run the command below. It writes into the gallery’s `docs/media/details` directory. To rebuild the intervening scenes, use the individual 25–29 commits in the repository history.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/studies.py -- 30 build/First-Light-V.blend
```

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 art/serve.py` and open [localhost](http://127.0.0.1:8000/). This local preview server supports byte ranges for chapter seeking. The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
