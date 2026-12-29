#!/usr/bin/env python3
import plistlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_FILE = ROOT / "themes" / "Presentation (Dark).xccolortheme"
OUT = ROOT / "lua" / "presentation-dark" / "colors.lua"

UPSTREAM = {
    "bg": "#292a31", "bg_alt": "#2D2D30", "bg_dark": "#171717", "bg_light": "#252526",
    "bg_highlight": "#2D2D30", "fg": "#FFFFFF", "fg_alt": "#D4D4D4", "fg_dark": "#9D9D9D",
    "fg_darker": "#6C7986", "keyword": "#FF7AB2", "string": "#FF8170", "comment": "#6C7986",
    "number": "#D9C97C", "boolean": "#FF7AB2", "function_name": "#67B7A4", "variable": "#67B7A4",
    "constant": "#4EB0CC", "type": "#6BDFFF", "property": "#67B7A4", "parameter": "#D2A8FF",
    "purple": "#D2A8FF", "preprocessor": "#FF7AB2", "attribute": "#FD8F3F", "operator": "#FFFFFF",
    "punctuation": "#FFFFFF", "swift_attribute": "#FD8F3F", "objc_directive": "#FF7AB2",
    "cursor": "#FF5257", "cursor_visual": "#8CD0E3", "cursor_line": "#2D2D30", "selection": "#FF7AB2",
    "visual": "#636F83", "visualmode_highlight_bg": "#636F83", "search": "#613315", "search_fg": "#FFCC02",
    "line_number": "#858585", "gutter_bg": "#292a31", "border": "#3E3E42", "separator": "#2D2D30",
    "status_bg": "#2D2D30", "status_fg": "#CCCCCC", "tab_active_bg": "#292a31", "tab_active_fg": "#FFFFFF",
    "tab_inactive_bg": "#2D2D30", "tab_inactive_fg": "#969696", "error": "#F14C4C", "warning": "#F1C232",
    "info": "#0099FF", "hint": "#4EB0CC", "git_add": "#67B7A4", "git_change": "#F1C232",
    "git_delete": "#F14C4C", "git_ignored": "#6C7986", "diff_add": "#263E1C", "diff_add_fg": "#67B7A4",
    "diff_delete": "#3E1F1C", "diff_delete_fg": "#F14C4C", "diff_change": "#3E3B1C", "diff_change_fg": "#F1C232",
    "todo": "#F1C232", "fixme": "#F14C4C", "note": "#0099FF", "pmenu_bg": "#454167", "pmenu_fg": "#CCCCCC",
    "pmenu_sel_bg": "#FF7AB2", "pmenu_sel_fg": "#FFFFFF", "pmenu_scrollbar": "#3E3E42",
    "scrollbar_thumb": "#686868", "fold_bg": "#2D2D30", "fold_fg": "#969696", "match_paren": "#0099FF",
    "inc_search": "#094771", "spell_bad": "#F14C4C", "spell_cap": "#F1C232", "spell_rare": "#0099FF",
    "spell_local": "#67B7A4", "debug_breakpoint": "#E51400", "debug_current_line": "#2D5016",
    "terminal_black": "#292a31", "terminal_red": "#F14C4C", "terminal_green": "#67B7A4",
    "terminal_yellow": "#F1C232", "terminal_blue": "#6BDFFF", "terminal_magenta": "#FF7AB2",
    "terminal_cyan": "#4EB0CC", "terminal_white": "#FFFFFF", "terminal_bright_black": "#6C7986",
    "terminal_bright_red": "#FF6B6B", "terminal_bright_green": "#5AC8FA", "terminal_bright_yellow": "#FFD60A",
    "terminal_bright_blue": "#007AFF", "terminal_bright_magenta": "#AF52DE", "terminal_bright_cyan": "#40E0D0",
    "terminal_bright_white": "#FFFFFF",
}

MAP = {
    "bg": ("src", "bg"), "bg_alt": ("src", "markup_bg"),
    "bg_dark": ("rescale", "bg_dark"), "bg_light": ("rescale", "bg_light"),
    "bg_highlight": ("src", "current_line"),
    "fg": ("src", "plain"), "fg_alt": ("up",), "fg_dark": ("up",), "fg_darker": ("src", "comment"),
    "keyword": ("src", "keyword"), "string": ("src", "string"), "comment": ("src", "comment"),
    "number": ("src", "number"), "boolean": ("alias", "keyword"),
    "function_name": ("src", "fn"), "variable": ("src", "var"), "constant": ("src", "constant"),
    "type": ("src", "type"), "property": ("alias", "function_name"), "parameter": ("src", "param"),
    "purple": ("alias", "parameter"),
    "preprocessor": ("src", "preprocessor"), "attribute": ("src", "attribute"),
    "operator": ("alias", "fg"), "punctuation": ("alias", "fg"),
    "swift_attribute": ("alias", "attribute"), "objc_directive": ("alias", "preprocessor"),
    "cursor": ("src", "insertion"), "cursor_visual": ("up",), "cursor_line": ("alias", "bg_highlight"),
    "selection": ("src", "selection"), "visual": ("alias", "selection"),
    "visualmode_highlight_bg": ("alias", "selection"),
    "search": ("up",), "search_fg": ("up",),
    "line_number": ("up",), "gutter_bg": ("alias", "bg"), "border": ("src", "border"),
    "separator": ("up",),
    "status_bg": ("up",), "status_fg": ("up",), "tab_active_bg": ("alias", "bg"),
    "tab_active_fg": ("alias", "fg"), "tab_inactive_bg": ("up",), "tab_inactive_fg": ("up",),
    "error": ("src", "error"), "warning": ("src", "warning"), "info": ("src", "analyzer"),
    "hint": ("src", "runtime"),
    "git_add": ("alias", "function_name"), "git_change": ("alias", "warning"),
    "git_delete": ("alias", "error"), "git_ignored": ("alias", "comment"),
    "diff_add": ("up",), "diff_add_fg": ("alias", "git_add"), "diff_delete": ("up",),
    "diff_delete_fg": ("alias", "git_delete"), "diff_change": ("up",), "diff_change_fg": ("alias", "git_change"),
    "todo": ("alias", "warning"), "fixme": ("alias", "error"), "note": ("alias", "info"),
    "pmenu_bg": ("up",), "pmenu_fg": ("up",), "pmenu_sel_bg": ("up",), "pmenu_sel_fg": ("alias", "fg"),
    "pmenu_scrollbar": ("up",), "scrollbar_thumb": ("up",), "fold_bg": ("up",), "fold_fg": ("up",),
    "match_paren": ("alias", "info"), "inc_search": ("up",),
    "spell_bad": ("alias", "error"), "spell_cap": ("alias", "warning"),
    "spell_rare": ("alias", "info"), "spell_local": ("alias", "git_add"),
    "debug_breakpoint": ("src", "breakpoint"), "debug_current_line": ("up",),
    "terminal_black": ("alias", "bg"), "terminal_red": ("alias", "error"),
    "terminal_green": ("alias", "git_add"), "terminal_yellow": ("alias", "warning"),
    "terminal_blue": ("alias", "type"), "terminal_magenta": ("alias", "keyword"),
    "terminal_cyan": ("alias", "constant"), "terminal_white": ("alias", "fg"),
    "terminal_bright_black": ("alias", "comment"), "terminal_bright_red": ("alias", "string"),
    "terminal_bright_green": ("src", "id_class"), "terminal_bright_yellow": ("alias", "number"),
    "terminal_bright_blue": ("src", "link"), "terminal_bright_magenta": ("alias", "parameter"),
    "terminal_bright_cyan": ("src", "decl_other"), "terminal_bright_white": ("alias", "fg"),
}

ORDER = list(MAP.keys())


def hexs(c):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(v))) for v in c[:3])


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def default_basis():
    f = ROOT / "themes" / "Default (Dark).xccolortheme"
    d = plistlib.loads(f.read_bytes())
    return tuple(float(x) * 255 for x in d["DVTSourceTextBackground"].split()[:3])


def sources():
    d = plistlib.loads(SRC_FILE.read_bytes())
    s = d["DVTSourceTextSyntaxColors"]
    bg = tuple(float(x) for x in d["DVTSourceTextBackground"].split())[:3]
    bg = tuple(v * 255 for v in bg)

    def c(spec):
        r, g, b, a = (float(x) for x in spec.split())
        chans = (r * 255, g * 255, b * 255)
        return tuple(chans[i] * a + bg[i] * (1 - a) for i in range(3))

    return {
        "bg": bg,
        "markup_bg": c(d["DVTMarkupTextBackgroundColor"]),
        "current_line": c(d["DVTSourceTextCurrentLineHighlightColor"]),
        "plain": c(s["xcode.syntax.plain"]),
        "comment": c(s["xcode.syntax.comment"]),
        "keyword": c(s["xcode.syntax.keyword"]),
        "string": c(s["xcode.syntax.string"]),
        "number": c(s["xcode.syntax.number"]),
        "fn": c(s["xcode.syntax.identifier.function"]),
        "var": c(s["xcode.syntax.identifier.variable"]),
        "constant": c(s["xcode.syntax.identifier.constant"]),
        "type": c(s["xcode.syntax.declaration.type"]),
        "param": c(s["xcode.syntax.identifier.variable.system"]),
        "preprocessor": c(s["xcode.syntax.preprocessor"]),
        "attribute": c(s["xcode.syntax.attribute"]),
        "insertion": c(d["DVTSourceTextInsertionPointColor"]),
        "selection": c(d["DVTSourceTextSelectionColor"]),
        "border": c(d["DVTMarkupTextBorderColor"]),
        "error": c(d["DVTScrollbarMarkerErrorColor"]),
        "warning": c(d["DVTScrollbarMarkerWarningColor"]),
        "analyzer": c(d["DVTScrollbarMarkerAnalyzerColor"]),
        "runtime": c(d["DVTScrollbarMarkerRuntimeIssueColor"]),
        "breakpoint": c(d["DVTScrollbarMarkerBreakpointColor"]),
        "link": c(d["DVTMarkupTextLinkColor"]),
        "id_class": c(s["xcode.syntax.identifier.class"]),
        "decl_other": c(s["xcode.syntax.declaration.other"]),
    }


def build():
    src = sources()
    basis = default_basis()
    out = {}
    for key in ORDER:
        spec = MAP[key]
        if spec[0] == "src":
            out[key] = hexs(src[spec[1]])
        elif spec[0] == "alias":
            out[key] = out[spec[1]]
        elif spec[0] == "rescale":
            up = hex_to_rgb(UPSTREAM[spec[1]])
            out[key] = hexs(tuple(src["bg"][i] * up[i] / basis[i] for i in range(3)))
        else:
            out[key] = UPSTREAM[key]
    return out


def main():
    p = build()
    lines = ["local colors = {"]
    for k in ORDER:
        lines.append('\t%s = "%s",' % (k, p[k]))
    lines.append("}")
    lines.append("")
    lines.append("return colors")
    lines.append("")
    OUT.write_text("\n".join(lines))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
