# First Light · Wild India

[Compare 33 and 35](https://nipunbatra.github.io/indian-wildlife/#compare=33-35) · [Close-ups](https://nipunbatra.github.io/indian-wildlife/#portraits) · [Head lift](https://nipunbatra.github.io/indian-wildlife/#movement=chital,33-35) · [Open the fan](https://nipunbatra.github.io/indian-wildlife/#display) · [Changelog](CHANGELOG.md) · [Watch edition VII](https://nipunbatra.github.io/indian-wildlife/#film=35) · [Download the 4K film, 8K print and Blender scene](https://github.com/nipunbatra/indian-wildlife/releases/tag/v7.0)

![Indian peafowl displaying at sunrise, with elephants and chital on the banks](docs/media/vii/social.jpg)

*A glint of sky* follows a family of elephants, a pair of chital and an Indian peacock at a lotus pond. The 32-second Blender animation was rendered at 3840 × 2160, with 768 individual frames at 24 fps. The web player streams 1080p video. Choose **Field mix** for the score and pond sounds or **Pond only** for the soundscape.

## Explore studies 34 and 35

- **34 · From grazing to alert** — Compare the [side of the doe’s neck and the lining of the ear](https://nipunbatra.github.io/indian-wildlife/#compare=33-34,chital-face). The cheek and the throat turn together as she lifts her head. Watch the change in [slow motion](https://nipunbatra.github.io/indian-wildlife/#movement=chital,33-35,20), then see the [jaw resume chewing](https://nipunbatra.github.io/indian-wildlife/#movement=jaw,33-35).
- **35 · A glint of sky** — Follow the [elephant’s blink](https://nipunbatra.github.io/indian-wildlife/#movement=blink,33-35), the [doe’s glance](https://nipunbatra.github.io/indian-wildlife/#movement=gaze,33-35) and the [peacock’s turn](https://nipunbatra.github.io/indian-wildlife/#movement=peacock,33-35). Choose **Eye** on an animal comparison for a macro view. In the [wide shot](https://nipunbatra.github.io/indian-wildlife/#movement=dawn,33-35), watch the mist on the far bank and the stag beside the open fan.

Select **1×** to cycle through full, half and quarter speed. Drag the timeline or use arrow keys to move a frame at a time. Pause to share that exact moment. The version selector also includes earlier clips for [the shoulder lift](https://nipunbatra.github.io/indian-wildlife/#movement=shoulder,24-30), [the first quill simulation](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,27-28) and [the first jaw study](https://nipunbatra.github.io/indian-wildlife/#movement=jaw,30-33).

- [The display](https://nipunbatra.github.io/indian-wildlife/#display) uses a fixed camera. Play all 217 frames at 24 fps or drag across 49 stills to follow individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of seven 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of the 35 studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-35). The common views depend on the earlier version. Animal views start at 06, eyespots at 12, portraits at 18, shoulders at 24, the jaw, lotus and water at 30, and the three eye views at 33. There are 2,821 available still comparisons.

| Folded at 00:16 | Rising at 00:19 | Spreading at 00:22 | Open at 00:25 |
| --- | --- | --- | --- |
| ![Folded train](docs/media/vii/fan/00.webp) | ![Feathers rising behind the head](docs/media/vii/fan/16.webp) | ![Quills moving apart](docs/media/vii/fan/32.webp) | ![Full display](docs/media/vii/fan/48.webp) |

## Inside the scene

The Blender scene opens on the wide view. Go to frame 1 to play from the start. Each of the 157 display feathers has its own pivot, spread, twist and bend. The [train script](art/train.py) samples a damped oscillator eight times per frame and saves the result in editable shape keys. A shared pulse moves the quill bases while the lighter tips follow with a delay. Five trunk poses are computed from rotations along a centreline. The skin, bristles and nails move with the calf’s first step. The [chital rig](art/cervical.py) deforms a continuous surface from the chest to the rear cheek. The chest, withers and atlas bones deform both the coat and the guard hairs. The [elephant shoulder](art/pacing.py) has separate controls for the shoulder blade and for the skin behind the elbow.

The [muzzle](art/muzzle.py) uses five editable shape keys. The [pond](art/water.py) combines three travelling swells, fine wind ripples and localized wakes. Each [lotus bloom](art/lotus.py) has separate petals, stamens, a seed cup and a pivot at the base of its stem.

The models, illumination, cameras and motion are built in Python. Three texture sheets in [images](images) were generated with OpenAI ImageGen. The script fits the pigments to the curved faces, flanks, ears and feather meshes using UV coordinates. Fine hairs, eyelids and quills are separate geometry. The [iris script](art/iris.py) lays down radial pigment on a curved mesh. Shape keys move the pigment within a fixed rim. The [lighting script](art/morning.py) adds a reflected treeline and three thin, moving layers of light over the pond. Those layers approximate sunlit mist. Under extreme magnification the eyelid edges still look sculpted, and the finest quills can shimmer at smaller playback sizes.

| Time | Frame | Camera movement |
| --- | --- | --- |
| [00:00](https://nipunbatra.github.io/indian-wildlife/#film=35,0) | 1 | Follow the crease around the adult elephant’s eye. |
| [00:02](https://nipunbatra.github.io/indian-wildlife/#film=35,2) | 49 | Move towards the flower as the stem bends. |
| [00:04](https://nipunbatra.github.io/indian-wildlife/#film=35,4) | 97 | Follow the calf, with the adult behind it. |
| [00:07.5](https://nipunbatra.github.io/indian-wildlife/#film=35,7.5) | 181 | Track the ripples as the calf lifts its trunk. |
| [00:09](https://nipunbatra.github.io/indian-wildlife/#film=35,9) | 217 | Tilt up from grazing height as the doe lifts her head. |
| [00:13](https://nipunbatra.github.io/indian-wildlife/#film=35,13) | 313 | Follow the bird’s eye through a turn. |
| [00:16](https://nipunbatra.github.io/indian-wildlife/#film=35,16) | 385 | Pull back in an arc as the train rises and opens. |
| [00:25.5](https://nipunbatra.github.io/indian-wildlife/#film=35,25.5) | 613 | Stay close to the eyespots as the surrounding fibres move. |
| [00:28.5](https://nipunbatra.github.io/indian-wildlife/#film=35,28.5) | 685 | Return to the wide view of the pond. |

The field mix combines a pond soundscape with **Still water** at 32% gain. In the Video Sequencer, mute channel one for ambience alone. **Ripples** is packed on channel three and muted by default. All three tracks were generated with OpenAI Sound. The music comes from the first edition. The water and bird sounds come from the third edition.

## Rebuild

Tested in Blender 5.3.1 on Apple silicon. The scripts use Blender’s Python and NumPy. The scene generator starts with an empty file, so run these commands from the repository root in a terminal. Render times vary with the Cycles device.

```sh
mkdir -p build/frames
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light-VII.blend
blender -b build/First-Light-VII.blend --python-exit-code 1 -P art/check_scene.py
blender -b build/First-Light-VII.blend --python-exit-code 1 -P art/render.py -- build/First-Light-VII-8K 7680 64 Lake 768
blender -b build/First-Light-VII.blend --python-exit-code 1 -P art/views.py -- build/views
```

The scene check verifies the skull attachment, eye pigments and glances, the packed assets, camera cuts, motion between frames, the spread of the train, the shoulder motion, the chewing pause, the movement of the quills, the lotus stems and the wake. The still uses the separate Lake camera and 16-bit PNG. The views script writes seven close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-VII.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 14 - 1 768 1
python3 art/film.py build/frames build/First-Light-VII-4K.mp4 --web build/web
```

If Blender stops during the film render, keep the completed JPEGs and replace the first frame number in `- 1 768 1` with the first missing or incomplete frame. For example, `- 532 768 1` resumes after `shot0531.jpg`. The encoder waits up to 20 minutes for each frame. If it times out, rerun the assembly command after rendering finishes.

For the silent fixed-camera study, render frames 385–601 inclusive. The interactive slider and video share the camera defined in `art/display.py`.

```sh
mkdir -p build/fixed
blender -b build/First-Light-VII.blend --python-exit-code 1 -P art/render.py -- build/fixed/pose 1920 8 Display 385 601 1
ffmpeg -framerate 24 -start_number 385 -i build/fixed/pose%04d.jpg -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 20 -g 48 -preset veryslow -movflags +faststart -an build/web/display.mp4
```

The [movement script](art/behaviour.py) renders nine pairs from the [edition VI scene](https://github.com/nipunbatra/indian-wildlife/releases/download/v6.0/First-Light-VI.blend) and the new scene. Use a fresh scratch folder after scene changes. The [still comparison script](art/studies.py) renders three macro views for 33 and fifteen close-ups each for 34 and 35. Run these scripts from the current checkout. They write the resulting comparisons into `docs/media`.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/behaviour.py -- build/pairs build/First-Light-VI.blend build/First-Light-VII.blend
blender -b --factory-startup --python-exit-code 1 -P art/studies.py -- 33 build/First-Light-VI.blend build/34.blend build/First-Light-VII.blend
```

Build the intermediate scene from [study 34](https://github.com/nipunbatra/indian-wildlife/tree/4d45862) using the same build command with an output path of `build/34.blend`. [Edition VI](https://github.com/nipunbatra/indian-wildlife/tree/v6.0) documents studies 31–33 and earlier comparison sets. Release tags retain their original media paths.

The site serves all seven films, the comparison sets and 8K zoom images. To keep the site small, editions I–IV store their shared video only once. Selecting the second mix downloads the complete main cut and a small file with alternate audio and MP4 headers. [The player](docs/mixes.js) uses them to restore the original MP4 in memory. Run `python3 art/alternate.py` with Python 3.10+ and FFprobe to rebuild the four files from [the archive](archive/media). The archive also holds superseded camera angles, display videos and scrub frames.

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 art/serve.py` and open [localhost](http://127.0.0.1:8000/). This local preview server supports byte ranges for chapter seeking. The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
