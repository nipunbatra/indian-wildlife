# First Light · Wild India

[Compare 35 and 39](https://nipunbatra.github.io/indian-wildlife/#compare=35-39) · [Watch the landing](https://nipunbatra.github.io/indian-wildlife/#movement=visitor,35-39) · [Follow the drops](https://nipunbatra.github.io/indian-wildlife/#movement=drops,35-39) · [All 39 studies](https://nipunbatra.github.io/indian-wildlife/#changelog) · [Changelog](CHANGELOG.md) · [Watch edition VIII](https://nipunbatra.github.io/indian-wildlife/#film=39) · [Download the 4K film, 8K print and Blender scene](https://github.com/nipunbatra/indian-wildlife/releases/tag/v8.0)

![Indian peafowl displaying at sunrise, with elephants and chital on the banks](docs/media/viii/social.jpg)

*A brief landing* opens on an elephant’s blink. A dragonfly settles on a lotus, the calf lifts a dripping trunk and a doe turns an ear before the peacock opens his train. The 32-second Blender animation was rendered at 3840 × 2160, with 768 individual frames at 24 fps. The web player streams 1080p video. Choose **Field mix** for the score and pond sounds or **Pond only** for the soundscape.

## Explore studies 36–39

- **36 · Under the lashes** — Watch the [elephant’s blink](https://nipunbatra.github.io/indian-wildlife/#movement=blink,35-39,31). Follow the ends of the lashes as the upper lid slides over the eye. Look for the narrow highlight on the [doe’s lower lid](https://nipunbatra.github.io/indian-wildlife/#compare=35-36,chital-eye).
- **37 · Threads of bronze** — Zoom into the [edges of an eyespot](https://nipunbatra.github.io/indian-wildlife/#compare=36-37,feathers), then slow down the [shiver of the train](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,35-39).
- **38 · Falling water** — Follow a drop from the [calf’s trunk](https://nipunbatra.github.io/indian-wildlife/#movement=drops,35-39) to its [ripples on the pond](https://nipunbatra.github.io/indian-wildlife/#movement=water,35-39).
- **39 · A brief landing** — A [dragonfly](https://nipunbatra.github.io/indian-wildlife/#compare=38-39,visitor) lands among the stamens of a pink lotus. Check where its legs meet the seed cup at [frame 23 of the close-up](https://nipunbatra.github.io/indian-wildlife/#movement=visitor,35-39,23). Switch to [the whole flower](https://nipunbatra.github.io/indian-wildlife/#movement=lotus,35-39) to watch it leave.

Select **1×** to cycle through full, half and quarter speed. Drag the timeline or use arrow keys to move a frame at a time. Pause to share that exact moment. The version selector also includes earlier clips for [the shoulder lift](https://nipunbatra.github.io/indian-wildlife/#movement=shoulder,24-30), [the first quill simulation](https://nipunbatra.github.io/indian-wildlife/#movement=feathers,27-28) and [the first jaw study](https://nipunbatra.github.io/indian-wildlife/#movement=jaw,30-33).

- [The display](https://nipunbatra.github.io/indian-wildlife/#display) uses a fixed camera. Play all 217 frames at 24 fps or drag across 49 stills to follow individual quills.
- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake) through 19 positions from −9° to +9°. Choose one of seven 4K close-ups. Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset and Escape to close.
- [Choose any two of the 39 studies](https://nipunbatra.github.io/indian-wildlife/#compare=1-39). The common views depend on the earlier version. Animal views start at 06, eyespots at 12, portraits at 18, shoulders at 24, the jaw, lotus and water at 30, the three eye views at 33, and the dragonfly and trunk tip at 35. There are 3,953 available still comparisons.

| Folded at 00:16 | Rising at 00:19 | Spreading at 00:22 | Open at 00:25 |
| --- | --- | --- | --- |
| ![Folded train](docs/media/viii/fan/00.webp) | ![Feathers rising behind the head](docs/media/viii/fan/16.webp) | ![Quills moving apart](docs/media/viii/fan/32.webp) | ![Full display](docs/media/viii/fan/48.webp) |

## Inside the scene

The Blender scene opens on the wide view. Go to frame 1 to play from the start. Each of the 157 display feathers has its own pivot, spread, twist and bend. The [train script](art/train.py) samples a damped oscillator eight times per frame and saves the result in editable shape keys. A shared pulse moves the quill bases while the lighter tips follow with a delay. Five trunk poses are computed from rotations along a centreline. The skin, bristles and nails move with the calf’s first step. The [chital rig](art/cervical.py) deforms a continuous surface from the chest to the rear cheek. The chest, withers and atlas bones deform both the coat and the guard hairs. The [elephant shoulder](art/pacing.py) has separate controls for the shoulder blade and for the skin behind the elbow.

The [muzzle](art/muzzle.py) uses five editable shape keys. The [pond](art/water.py) combines three travelling swells, fine wind ripples and localized wakes. Each [lotus bloom](art/lotus.py) has separate petals, stamens, a seed cup and a pivot at the base of its stem.

The [eyelids](art/blink.py) use intermediate shapes along the surface of the eye. The [runoff script](art/runoff.py) computes trajectories from the moving tips of the trunks. The [dragonfly](art/visitor.py) has independent controls for its head, abdomen, legs and wings. It shares a moving reference point with the seed cup, so the feet stay planted while the flower sways.

The models, illumination, cameras and motion are built in Python. Three texture sheets in [images](images) were generated with OpenAI ImageGen. The script fits the pigments to the curved faces, flanks, ears and feather meshes using UV coordinates. Fine hairs, eyelids and quills are separate geometry. The [iris script](art/iris.py) lays down radial pigment on a curved mesh. Shape keys move the pigment within a fixed rim. The [lighting script](art/morning.py) adds a reflected treeline and three thin, moving layers of light over the pond. Those layers approximate sunlit mist. Under extreme magnification the eyelid edges still look sculpted, and the finest quills can shimmer at smaller playback sizes.

| Time | Frame | Camera movement |
| --- | --- | --- |
| [00:00](https://nipunbatra.github.io/indian-wildlife/#film=39,0) | 1 | Follow the crease around the adult elephant’s eye. |
| [00:02](https://nipunbatra.github.io/indian-wildlife/#film=39,2) | 49 | Move towards the lotus as a dragonfly lands on the seed cup. |
| [00:04](https://nipunbatra.github.io/indian-wildlife/#film=39,4) | 97 | Follow the calf, with the adult behind it. |
| [00:07.5](https://nipunbatra.github.io/indian-wildlife/#film=39,7.5) | 181 | Track the wet rim of the calf’s trunk and the drops below it. |
| [00:09](https://nipunbatra.github.io/indian-wildlife/#film=39,9) | 217 | Tilt up from grazing height as the doe lifts her head. |
| [00:13](https://nipunbatra.github.io/indian-wildlife/#film=39,13) | 313 | Follow the bird’s eye through a turn. |
| [00:16](https://nipunbatra.github.io/indian-wildlife/#film=39,16) | 385 | Pull back in an arc as the train rises and opens. |
| [00:25.5](https://nipunbatra.github.io/indian-wildlife/#film=39,25.5) | 613 | Stay close to the eyespots as the surrounding fibres move. |
| [00:28.5](https://nipunbatra.github.io/indian-wildlife/#film=39,28.5) | 685 | Return to the wide view of the pond. |

The field mix combines a pond soundscape with **Still water** at 32% gain. In the Video Sequencer, mute channel one for ambience alone. **Ripples** is packed on channel three and muted by default. All three tracks were generated with OpenAI Sound. The music comes from the first edition. The water and bird sounds come from the third edition.

## Rebuild

Tested in Blender 5.3.1 on Apple silicon. The scripts use Blender’s Python and NumPy. The scene generator starts with an empty file, so run these commands from the repository root in a terminal. Render times vary with the Cycles device.

```sh
mkdir -p build/frames
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light-VIII.blend
blender -b build/First-Light-VIII.blend --python-exit-code 1 -P art/check_scene.py
blender -b build/First-Light-VIII.blend --python-exit-code 1 -P art/render.py -- build/First-Light-VIII-8K 7680 64 Lake 768
blender -b build/First-Light-VIII.blend --python-exit-code 1 -P art/views.py -- build/views
```

The scene check verifies the skull attachment, eye pigments and glances, the packed assets, camera cuts, motion between frames, the spread of the train, the shoulder motion, the chewing pause, the movement of the quills, the lotus stems, the wake, all 20 water impacts, the four wings and six points of contact on the seed cup. The still uses the separate Lake camera and 16-bit PNG. The views script writes seven close-ups and eighteen off-axis views to `build/views`, and the fixed-camera poses to `build/fan`. The central view comes from the 8K still.

For the film, install FFmpeg with libx264 and Python 3. Use an empty frames directory. The assembly script expects every frame to be present and can wait for a render in progress.

```sh
blender -b build/First-Light-VIII.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 14 - 1 768 1
python3 art/film.py build/frames build/First-Light-VIII-4K.mp4 --web build/web
```

If Blender stops during the film render, keep the completed JPEGs and replace the first frame number in `- 1 768 1` with the first missing or incomplete frame. For example, `- 532 768 1` resumes after `shot0531.jpg`. The encoder waits up to 20 minutes for each frame. If it times out, rerun the assembly command after rendering finishes.

For the silent fixed-camera study, render frames 385–601 inclusive. The interactive slider and video share the camera defined in `art/display.py`.

```sh
mkdir -p build/fixed
blender -b build/First-Light-VIII.blend --python-exit-code 1 -P art/render.py -- build/fixed/pose 1920 8 Display 385 601 1
ffmpeg -framerate 24 -start_number 385 -i build/fixed/pose%04d.jpg -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 20 -g 48 -preset veryslow -movflags +faststart -an build/web/display.mp4
```

The [movement script](art/behaviour.py) renders nine pairs from the [edition VII scene](https://github.com/nipunbatra/indian-wildlife/releases/download/v7.0/First-Light-VII.blend) and the new scene. Use a fresh scratch folder after scene changes. The [still comparison script](art/studies.py) produces seventeen views for each of studies 35–39. Both scripts write directly to `docs/media`. Add `--missing` immediately before `35` to fill gaps in an existing set.

```sh
blender -b --factory-startup --python-exit-code 1 -P art/behaviour.py -- build/pairs build/First-Light-VII.blend build/First-Light-VIII.blend
blender -b --factory-startup --python-exit-code 1 -P art/studies.py -- 35 build/First-Light-VII.blend build/36.blend build/37.blend build/38.blend build/First-Light-VIII.blend
```

Build the intermediate scenes from [study 36](https://github.com/nipunbatra/indian-wildlife/tree/178db57), [study 37](https://github.com/nipunbatra/indian-wildlife/tree/16522b4) and [study 38](https://github.com/nipunbatra/indian-wildlife/tree/b9470cd) with the same build command and corresponding output paths. [Edition VII](https://github.com/nipunbatra/indian-wildlife/tree/v7.0) documents studies 34 and 35. Release tags retain their original media paths.

The site serves all eight films, the comparison sets and 8K zoom images. To keep the site small, editions I–VII store their shared video only once. Selecting the second mix downloads the complete main cut and a small file with alternate audio and MP4 headers. [The player](docs/mixes.js) uses them to restore the original MP4 in memory. Run `python3 art/alternate.py` with Python 3.10+ and FFprobe to rebuild the seven files from [the archive](archive/media). The archive also holds superseded camera angles, display videos and scrub frames.

The [original edition](https://github.com/nipunbatra/indian-wildlife/tree/v1.0) has its own build instructions. [The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py).

## Run the gallery

Run `python3 art/serve.py` and open [localhost](http://127.0.0.1:8000/). This local preview server supports byte ranges for chapter seeking. The site uses native HTML, CSS and JavaScript. All artwork, type and audio are served locally. Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
