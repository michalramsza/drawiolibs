# drawiolibs

Simple shape libraries for the [draw.io](https://www.drawio.com) app.

A library adds a set of ready-made elements to the draw.io sidebar. You drag
them onto the canvas, connect them with ordinary arrows and edit their text.
Elements are copied into your diagram, so others can open it without having the
library.

The repository currently contains one library:

| Library    | File                                         | Use it for                                     |
|------------|----------------------------------------------|------------------------------------------------|
| Petri nets | [`dist/petri-nets.xml`](dist/petri-nets.xml) | Petri nets with places, tokens and transitions |

![A small Petri net drawn with the library](docs/petri-nets.png)

With the Petri net library you can:

- **Draw places and transitions**, including places with a token and
  transitions with a label inside, such as *(a1,check)*.
- **Label every element** above, inside and below the shape. Labels move with
  the shape and stay centred when you resize it.
- **Write labels in LaTeX**, for example `\(p_1\)` or `\(t_{12}\)`. See
  [Mathematical notation](#mathematical-notation).
- **Connect elements** at four points: top, right, bottom and left.
- **Get matching arrows automatically.** Arrows drawn from an element are
  straight, black and 2 pt thick. Your draw.io defaults don't change.

## Getting started

1. Clone or download this repository.
2. In draw.io, choose **File > Open Library** and select
   `dist/petri-nets.xml`.
3. Drag elements from the **petri-nets** section of the sidebar onto the canvas.

After updating the library, remove it from the sidebar and open it again.
Elements that are already in a diagram don't change.

## Petri net library

### Elements

| Element             | Description                     |
|---------------------|---------------------------------|
| Place               | Circle                          |
| Place with token    | Circle with a dot in the middle |
| Transition          | Black bar                       |
| Labelled transition | Box with text inside            |

### Editing text

Double-click above, inside or below a shape, type, and click on empty canvas to
finish. This also works for fields that are still empty.

To show several tokens in a place, double-click inside it and type a number.

The top and bottom labels can't be dragged, because draw.io would detach them
from the shape.

### Connecting elements

Hover over an element until its connection points appear, then drag from one of
them to a point on another element. If the element moves instead, click on empty
canvas to deselect it and try again.

The arrow style comes from the element where the arrow starts. Arrows that start
at other shapes use your draw.io default.

### Mathematical notation

draw.io can render LaTeX in labels. Turn on **Mathematical typesetting** for
each diagram, with nothing selected:

- **Modern interface:** right-hand panel, **Page** tab, under **Options**.
- **Simple interface:** right-hand panel, **Diagram** tab, under **Options**.

Then write formulas between `\(` and `\)`:

| Type this                  | Use it for                            |
|----------------------------|---------------------------------------|
| `\(p_1\)`                  | A place name                          |
| `\(t_{12}\)`               | A transition name with a longer index |
| `\((a_1,\mathit{check})\)` | Text inside a labelled transition     |

While the option is off, labels show the raw text. Single dollar signs, as in
`$p_1$`, don't work.

## Changing or adding elements

Each element is a separate file in `src/<library>/`, containing a plain draw.io
`<mxGraphModel>`. The build script packs them into `dist/<library>.xml`:

```bash
python3 build.py
```

It needs only Python 3, with no extra packages.

- **Order and names** come from the file names: `20-place-with-token.xml`
  becomes *Place with token*, and lower numbers come first.
- **A new library** is a new folder in `src/`.
- **Don't edit files in `dist/`**, by hand or in draw.io. The next build
  overwrites them.

## License

[GNU General Public License v3.0](LICENSE)
