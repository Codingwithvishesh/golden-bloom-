# Golden Circle Bloom

A golden circle bloom coded in pure Python. Growing circles and sharp turns weave a glowing flower.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **golden_circle_bloom.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("golden_circle_bloom", every=2)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
Each round the turtle moves forward, turns 144 degrees and draws a circle that grows with the loop. White and gold lines alternate, and together they weave a glowing flower.

## Follow
Instagram: @codingwithvishesh
