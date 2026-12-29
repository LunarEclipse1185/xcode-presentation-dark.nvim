# xcode-presentation-dark.nvim

A fork of [fraeso/xcodedark.nvim](https://github.com/fraeso/xcodedark.nvim) that adds a
`presentation-dark` colorscheme derived from Xcode's built-in **Presentation (Dark)**
theme, plus first-class 256-color support for terminals without truecolor (e.g. Apple
Terminal).

The upstream `xcodedark` colorscheme is untouched; this fork only adds a sibling.

## Repository layout

```
colors/presentation-dark.lua        entry point (:colorscheme presentation-dark)
lua/presentation-dark/              module (forked from lua/xcodedark/, retargeted palette)
lua/presentation-dark/colors.lua    GENERATED palette - do not edit by hand
tools/generate_colors.py            palette generator
themes/Presentation (Dark).xccolortheme   source theme
themes/Default (Dark).xccolortheme        basis theme (for background rescaling)
showcase/tokens.lua                 every token class, for visual comparison
```

## The approach

The palette is not hand-written; it is **derived** from the Xcode theme by
`tools/generate_colors.py`, so it can be re-derived whenever the source changes.

Each palette key falls into exactly one of four policies:

1. **sourced** - take the color straight from a token in `Presentation (Dark)`.
   e.g. `keyword` <- `xcode.syntax.keyword`, `info` <- `DVTScrollbarMarkerAnalyzerColor`,
   `hint` <- `DVTScrollbarMarkerRuntimeIssueColor`, `border` <- `DVTMarkupTextBorderColor`.
2. **alias** - no distinct source, but upstream collapses it onto another key, so we do
   the same. e.g. `boolean` = `keyword`, `property` = `function_name`, `operator` = `fg`.
3. **rescale** - a background shade with no source. Upstream's values were tuned against
   Xcode's *Default (Dark)* background, so we rescale them by the per-channel ratio
   between this theme's `bg` and that basis:
   `bg_dark = bg * (upstream.bg_dark / basis)`, same for `bg_light`.
4. **up** - no source and no upstream collapsing rule that applies; copy upstream's tuned
   value verbatim (e.g. `search`, `diff_*`, `pmenu_bg`, `line_number`, `fg_alt`).

Additional rules:

- **Alpha** - any source color with `alpha < 1` is composited over the theme background
  before conversion, so translucency is not silently dropped.
- **Collapsing** - equality groups are kept the same as upstream where the source does
  not contradict them (e.g. `terminal_blue` = `type`, `terminal_cyan` = `constant`).
- **Diagnostics** - Xcode's four severities are Error / Warning / Analyzer / RuntimeIssue;
  Neovim's are Error / Warn / Info / Hint, mapped as `info` <- Analyzer,
  `hint` <- RuntimeIssue.

Because the derivation is total, every key is either sourced, aliased, rescaled, or copied
from upstream - there are no undefined slots.

## Regenerating the palette

Requires Python 3 (standard library only):

```
python3 tools/generate_colors.py
```

This rewrites `lua/presentation-dark/colors.lua`.

## 256-color support

The theme is truecolor-first, like upstream. For terminals without 24-bit color, pair it
with a runtime downsampler (a `ColorScheme`/Themify hook that converts each resolved
highlight's `guifg`/`guibg` to the nearest xterm-256 index and turns `termguicolors` off).
The companion shim used with this fork lives in the author's Neovim config
(`lua/elena/colors256.lua`).

## Usage

```lua
require("presentation-dark").setup({
  transparent = false,
  integrations = { telescope = true, nvim_tree = true, gitsigns = true },
})
vim.cmd.colorscheme("presentation-dark")
```

To wire it into **Themify**, put the repo on `runtimepath` and register it as a local
scheme (names without `/` are local):

```lua
vim.opt.rtp:append(vim.fn.expand("~/Programming/xcode-presentation-dark.nvim"))
require("themify").setup({
  { "presentation-dark" },
  -- ...
})
```

## Showcase

`showcase/tokens.lua` exercises keywords, comments (line/block/doc), LDoc annotations,
strings (single/double/long/escaped), numbers (int/float/hex/hex-float), booleans/nil,
every operator and punctuation class, functions/methods/varargs, table fields, control
flow, labels/goto, and builtins - so you can compare token coverage visually.

## Acknowledgments

Upstream theme and module structure: [fraeso/xcodedark.nvim](https://github.com/fraeso/xcodedark.nvim).
Palette derived from Xcode's "Presentation (Dark)" theme.
