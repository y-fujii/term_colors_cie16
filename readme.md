# 16 terminal colors using CIECAM16 color appearance model

The colors are optimized as (bright|dark) as possible within sRGB color space while maintaining the chroma M = 100/3.  They keep good readability even when using transparency or wallpaper as a background.

# Values

<div style="display: flex; line-height: 1.5">
	<div style="margin: 0; padding: 1em 1.5em; background: #e8e8e8">
		<code style="color: #000000">000000</code><br>
		<code style="color: #b56352">b56352</code><br>
		<code style="color: #4d8e59">4d8e59</code><br>
		<code style="color: #977a1c">977a1c</code><br>
		<code style="color: #607cbd">607cbd</code><br>
		<code style="color: #9e66a1">9e66a1</code><br>
		<code style="color: #008e9d">008e9d</code><br>
		<code style="color: #7e7e7e">7e7e7e</code><br>
		<code style="color: #4f4f4f">4f4f4f</code><br>
		<code style="color: #b56352">b56352</code><br>
		<code style="color: #4d8e59">4d8e59</code><br>
		<code style="color: #977a1c">977a1c</code><br>
		<code style="color: #607cbd">607cbd</code><br>
		<code style="color: #9e66a1">9e66a1</code><br>
		<code style="color: #008e9d">008e9d</code><br>
		<code style="color: #ffffff">ffffff</code><br>
	</div>
	<div style="margin: 0; padding: 1em 1.5em; background: #404040">
		<code style="color: #000000">000000</code><br>
		<code style="color: #ffae9e">ffae9e</code><br>
		<code style="color: #9fd6a5">9fd6a5</code><br>
		<code style="color: #e0c374">e0c374</code><br>
		<code style="color: #afc5fd">afc5fd</code><br>
		<code style="color: #e4b3e5">e4b3e5</code><br>
		<code style="color: #87d4e2">87d4e2</code><br>
		<code style="color: #afafaf">afafaf</code><br>
		<code style="color: #5a5a5a">5a5a5a</code><br>
		<code style="color: #ffae9e">ffae9e</code><br>
		<code style="color: #9fd6a5">9fd6a5</code><br>
		<code style="color: #e0c374">e0c374</code><br>
		<code style="color: #afc5fd">afc5fd</code><br>
		<code style="color: #e4b3e5">e4b3e5</code><br>
		<code style="color: #87d4e2">87d4e2</code><br>
		<code style="color: #ffffff">ffffff</code><br>
	</div>
</div>

# Notes

It is highly recommended to use gamma corrected rendering on terminals (and wayland compositors when using transparency). Set `"[main] gamma-correct-blending = yes"` on foot and `"WLR_RENDERER=vulkan"` on sway for instance.
