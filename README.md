# First Light · Wild India

[Watch the film](https://nipunbatra.github.io/indian-wildlife/) · [Compare versions](https://nipunbatra.github.io/indian-wildlife/#compare=1-6) · [Changelog](CHANGELOG.md) · [Download the masters](https://github.com/nipunbatra/indian-wildlife/releases/tag/v1.0)

![Peacock at a lotus pond, with elephants in the shallows and chital on the far bank](docs/media/social.jpg)

A 32-second animated miniature made in Blender. A lotus opens the film. The camera crosses to the elephants, pauses by a stag and hind, then moves in for a close view of the peacock before pulling back to show the lake.

The site streams two 1080p editions of the same picture. **Ripples** is the brighter score on the 4K master. **Still water** is the quieter alternate. Switch scores in the player. Both instrumentals were generated with OpenAI Sound and edited for timing, level and fades.

## Explore

- [Move the camera](https://nipunbatra.github.io/indian-wildlife/#view=lake). The wide view uses 19 pre-rendered positions on a real Blender camera arc from −9° to +9°. Choose any of four 4K studies for a closer look.
- Scroll, pinch, double-click or use + and − to zoom. Drag or use the arrow keys to pan. Use 0 to reset. Escape closes a viewer.
- [Compare the lighting](https://nipunbatra.github.io/indian-wildlife/#compare=5-6). Move the divider and choose any two of the six stages. Copy the address to share a pairing or camera angle.

## Open in Blender

Use the packed file in [Releases](https://github.com/nipunbatra/indian-wildlife/releases). It opens at the wide shot. Go to frame 1 to play from the beginning. The timeline runs for 768 frames at 24 fps. Markers cut between five cameras at frames 1, 121, 265, 385 and 529. The static master is an additional camera. In the Video Sequencer, mute the Ripples strip and unmute the First Light strip for the quieter score. Both sounds are packed.

The animals, leaves, plume barbs, petals and ridges are procedural geometry with local materials. The peacock’s head and train, elephants’ trunks, deer heads, water, pollen and flock have animation. The animals remain on their respective banks. The 8K still is a separate high-sample render. The film uses 256 Cycles renders at 3840 × 2160 with optical-flow in-betweens at 24 fps. Subtle shimmer is possible on very fine filaments.

## Rebuild

Tested in Blender 5.3.1 on Apple silicon. Use a compatible Cycles device or CPU. Run from the repository root.

```sh
mkdir -p build/frames
blender -b --factory-startup --python-exit-code 1 -P art/build.py -- build/First-Light.blend
blender -b build/First-Light.blend --python-exit-code 1 -P art/render.py -- build/First-Light-8K 7680 64 Lake 768
blender -b build/First-Light.blend --python-exit-code 1 -P art/views.py -- build/views
python3 art/poster.py
```

For the film, install FFmpeg with libx264 and use a Python environment with numpy and opencv-python. The optional last argument to render.py is the frame step. Omit the step to render every frame natively. The assembly command below expects a step of three.

```sh
blender -b build/First-Light.blend --python-exit-code 1 -P art/render.py -- build/frames/shot 3840 8 - 1 768 3
python3 art/film.py build/frames build/First-Light-4K.mp4
ffmpeg -i build/First-Light-4K.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -crf 18 -preset medium -c:a copy -movflags +faststart build/first-light.mp4
ffmpeg -i build/first-light.mp4 -i docs/media/first-light.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t 32 build/dawn.mp4
```

## Run the gallery

The static site is served from `docs/`. Run `python3 -m http.server 8000 --directory docs` and open [localhost](http://localhost:8000/). The JavaScript and CSS use browser features directly. All artwork, type and audio are served locally.

[The Blue Hour](docs/media/blue-hour.svg) is a separate vector engraving made with [standard Python](art/poster.py). Cormorant Garamond and DM Sans are distributed with their [font licenses](docs/type).
