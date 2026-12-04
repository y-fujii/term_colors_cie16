# 16 terminal colors using CIECAM16 color appearance model

The colors are optimized as (bright|dark) as possible within sRGB color space while maintaining the chroma M = 100/3.  They keep good readability even when using transparency or wallpaper as a background.

<img src="examples/screenshot.png" width="192">

## Values

```
Light mode:
000000
b56352
4d8e59
977a1c
607cbd
9e66a1
008e9d
7e7e7e
4f4f4f
b56352
4d8e59
977a1c
607cbd
9e66a1
008e9d
ffffff

Dark mode:
000000
ffae9e
9fd6a5
e0c374
afc5fd
e4b3e5
87d4e2
afafaf
5a5a5a
ffae9e
9fd6a5
e0c374
afc5fd
e4b3e5
87d4e2
ffffff
```

## Notes

It is highly recommended to use gamma corrected rendering on terminals (and wayland compositors when using transparency). Set `[main] gamma-correct-blending = yes` on foot and `WLR_RENDERER=vulkan` on sway for instance.
