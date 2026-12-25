# First Light · Wild India

[Watch the film](https://nipunbatra.github.io/indian-wildlife/#film=33) · [Compare 30 and 33](https://nipunbatra.github.io/indian-wildlife/#compare=30-33,jaw) · [Close-ups](https://nipunbatra.github.io/indian-wildlife/#portraits) · [Movement](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,30-33) · [Open the fan](https://nipunbatra.github.io/indian-wildlife/#display) · [Changelog](CHANGELOG.md) · [4K film, 8K still and Blender scene](https://github.com/nipunbatra/indian-wildlife/releases/tag/v6.0)

![Indian peafowl displaying at sunrise, with elephants and chital on the banks](docs/media/vi/social.jpg)

*A ripple at dawn* follows a family of elephants, a pair of chital and an Indian peacock at a lotus pond. It is a Blender animation.

Blender Cycles rendered all 768 frames of this 32-second film at 3840 × 2160. The gallery streams a 1080p copy at 24 fps. **Field mix** combines the pond soundscape with music. **Pond only** plays just the water and birds. Both options use audio generated with OpenAI Sound for earlier editions.

## Explore studies 31–33

- **31 · A mouthful of grass** — Follow the [doe’s jaw](https://nipunbatra.github.io/indian-wildlife/#compare=30-31,jaw) or [watch her chew](https://nipunbatra.github.io/indian-wildlife/#movement=jaw,30-33,31). One surface now runs from the bridge of the nose to the chin. The lower lip drops and moves sideways, the cheek tightens, then both relax.
- **32 · Steadier eyespots** — Inspect the [webs between the barbs](https://nipunbatra.github.io/indian-wildlife/#compare=31-32,feathers). In [slow motion](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,30-33), follow the blue centre as the outer fibres move. The denser centre and more restrained movement reduce shimmer.
- **33 · A ripple at dawn** — Inspect the [lotus](https://nipunbatra.github.io/indian-wildlife/#compare=32-33,lotus), then [watch its stem sway](https://nipunbatra.github.io/indian-wildlife/#movement=lotus,30-33). Follow [ripples from the calf’s trunk](https://nipunbatra.github.io/indian-wildlife/#movement=water,30-33,16). The [two banks](https://nipunbatra.github.io/indian-wildlife/#compare=30-33) have flowering sedges and dark wet edges on the stones.

Select **1×** to cycle through full, half and quarter speed. Drag the timeline or use arrow keys to move a frame at a time. Pause to share that exact moment. The version selector also includes earlier clips for [the shoulder lift](https://nipunbatra.github.io/indian-wildlife/#movement=shoulder,24-30), [the first quill simulation](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,27-28) and the two previous sets.

- [The display](https://nipunbatra.github.io/indian-wildlife/#display) uses a fixed camera. Play all 217 frames at 24 fps or drag across 49 stills to follow individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of seven 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of the 33 studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-33). The common views depend on the earlier version. Animal views start at 06, eyespots at 12, portraits at 18, shoulders at 24, and the jaw, lotus and water at 30. There are 2,361 available still comparisons.

| Folded at 00:16 | Rising at 00:19 | Spreading at 00:22 | Open at 00:25 |
| --- | --- | --- | --- |
| ![Folded train](docs/media/vi/fan/00.webp) | ![Feathers rising behind the head](docs/media/vi/fan/16.webp) | ![Quills moving apart](docs/media/vi/fan/32.webp) | ![Full display](docs/media/vi/fan/48.webp) |

## Inside the scene

The Blender scene opens on the wide view. Go to frame 1 to play from the start. Each of the 157 display feathers has its own pivot, spread, twist and bend. The [train script](art/train.py) samples a damped oscillator eight times per frame and saves the result in editable shape keys. A shared pulse moves the quill bases while the lighter tips follow with a delay. Five trunk poses are computed from rotations along a centreline. The skin, bristles and nails move with the calf’s first step. The [chital rig](art/cervical.py) deforms a single mesh from the chest to the top of the neck. Short hairs follow the same arcs. The [elephant shoulder](art/pacing.py) has separate controls for the shoulder blade and for the skin behind the elbow.

The [muzzle](art/muzzle.py) uses five editable shape keys. The [pond](art/water.py) combines three travelling swells, fine wind ripples and localized wakes. Each [lotus bloom](art/lotus.py) has separate petals, stamens, a seed cup and a pivot at the base of its stem.

The models, illumination, cameras and motion are built in Python. Three texture sheets in [images](images) were generated with OpenAI ImageGen. The script fits the pigments to the curved faces, flanks, ears and feather meshes using UV coordinates. Fine hairs, eyelids and quills are separate geometry. The transitions between the head and neck are still visible from some angles. Very thin strands can still flicker when the video is downscaled.

| Time | Frame | Camera movement |
| --- | --- | --- |
| 00:00 | 1 | Follow the crease around the adult elephant’s eye. |
| 00:02 | 49 | Move towards the flower as the stem bends. |
| 00:04 | 97 | Follow the calf, with the adult behind it. |
| 00:07.5 | 181 | Track the ripples as the calf lifts its trunk. |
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
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light-VI.blend
blender -b build/First-Light-VI.blend --python-exit-code 1 -P art/check_scene.py
blender -b build/First-Light-VI.blend --python-exit-code 1 -P art/render.py -- build/First-Light-VI-8K 7680 64 Lake 768
blender -b build/First-Light-VI.blend --python-exit-code 1 -P art/views.py -- build/views
```

The scene check verifies the packed assets, camera cuts, motion between frames, the spread of the train, the shoulder drivers, the chewing pause, the movement of the quills, the lotus stems and the wake. The still uses the separate Lake camera and 16-bit PNG. The views script writes seven close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-VI.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 13 - 1 768 1
python3 art/film.py build/frames build/First-Light-VI-4K.mp4 --web build/web
```

For the silent fixed-camera study, render frames 385–601 inclusive. The interactive slider and video share the camera defined in `art/display.py`.

```sh
mkdir -p build/fixed
blender -b build/First-Light-VI.blend --python-exit-code 1 -P art/render.py -- build/fixed/pose 1920 8 Display 385 601 1
ffmpeg -framerate 24 -start_number 385 -i build/fixed/pose%04d.jpg -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 20 -g 48 -preset veryslow -movflags +faststart -an build/web/display.mp4
```

The [movement script](art/behaviour.py) uses the [version 30 scene](https://github.com/nipunbatra/indian-wildlife/releases/download/v5.0/First-Light-V.blend) and the new scene to render six fixed-camera comparisons at 24 fps in both orientations. Use a fresh scratch folder for changed scenes. The [still comparison script](art/studies.py) writes twelve matching views per new study. For version 30 it adds just the three new views.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/behaviour.py -- build/pairs build/First-Light-V.blend build/First-Light-VI.blend
blender -b --factory-startup --python-exit-code 1 -P art/studies.py -- 33 build/First-Light-VI.blend
```

Build the intervening scenes from [study 31](https://github.com/nipunbatra/indian-wildlife/tree/9f22747) and [study 32](https://github.com/nipunbatra/indian-wildlife/tree/4c9e518). [Edition V](https://github.com/nipunbatra/indian-wildlife/tree/v5.0) documents how to reproduce previous motion clips. The active site serves all film cuts, comparison sets and 8K zoom images. Superseded camera angles, display videos and scrub frames are in [archive/media](archive/media). The release tags retain their original file paths.

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 art/serve.py` and open [localhost](http://127.0.0.1:8000/). This local preview server supports byte ranges for chapter seeking. The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
