# 16 terminal colors using CIECAM16 color appearance model

The colors are optimized as (bright|dark) as possible within sRGB color space while maintaining the colorfulness M = 100/3.  It keeps good readability even when using transparency or wallpaper as a background.

<img src="examples/screenshot.png" width="192">

Font: [Iosevka Curly](https://github.com/be5invis/iosevka)

The values in the image above are slightly different from those in the latest version due to code changes.  Please refer the latest values shown below.

## Values

```
Light mode:
000000
b66352
4d8f59
977a1c
607cbd
9e67a1
008e9e
7e7e7e
4f4f4f
b66352
4d8f59
977a1c
607cbd
9e67a1
008e9e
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
5b5b5b
ffae9e
9fd6a5
e0c374
afc5fd
e4b3e5
87d4e2
ffffff
```

## Notes

- It is highly recommended to use gamma corrected rendering on both terminals and wayland compositors.  Set `[main] gamma-correct-blending = yes` on [foot](https://codeberg.org/dnkl/foot) and `WLR_RENDERER=vulkan` on [sway](https://swaywm.org/) for instance ([Ref.](https://github.com/swaywm/wlroots/issues/1703)).
- CIECAM16 model does not yield the reference white color at (J, M, h) = (100, 0, 0) ([Ref.](https://github.com/colour-science/colour/issues/1228)).  I don't know whether it is the result of human perception or an accuracy problem of the model.  In any case, the behavior is not suitable for generating terminal colors, that's why `discount_illuminant=True` is used.
