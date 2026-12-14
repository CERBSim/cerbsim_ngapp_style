# CERBSim style guide for ngapp apps

These are defaults. An explicit instruction from the user, or an existing deliberate choice
in the app, takes precedence. Do not change such choices to match this guide. Where the
guide and the user disagree, follow the user.

Character: clear and structured, for engineers and mathematicians. Professional, not
decorated. The reference is a typeset paper, not a consumer web app.

## Setup

```python
import cerbsim_ngapp_style as cb
cb.install(app)              # once, after App.__init__
bar.ui_class = cb.app_bar    # classes are module attributes, see CLASSES.md
```

`CLASSES.md` lists every class. Look there before writing a new one.

## Values come from tokens

Use the CSS variables of the package instead of literal values, so that light and dark
theme, and a later change of the brand, reach every app.

| Kind | Tokens |
|------|--------|
| Text | `--fg`, `--fg-muted`, `--fg-subtle`, `--fg-faint` |
| Surfaces | `--bg`, `--bg-muted`, `--surface`, `--panel`, `--panel-header` |
| Lines | `--border`, `--border-strong`, `--border-faint` |
| Accent | `--accent`, `--accent-subtle` (tint), `--accent-border` |
| States | `--success`, `--warning`, `--danger`, each with `-bg` |
| Sizes | `--t-tiny` 11, `--t-micro` 12, `--t-small` 13, `--t-body` 15, `--t-h1` 20 px |
| Rows | `--row` 24, `--row-head` 28, `--row-bar` 36 px |
| Spacing | `--sp-2` 4, `--sp-3` 8, `--sp-4` 12, `--sp-5` 16 px |
| Radius | `--r-sm` 4 px, `--r-pill` for status pills |

`--blue-*`, `--slate-*`, `--petrol-*` are the raw scales; prefer the semantic tokens above.
For plots and 3D scenes, which cannot read CSS variables: `cb.accent_hex()`, `cb.ACCENT`,
`cb.VIEWPORT_CLEAR`.

Domain colours (for example two windings, material groups) are fine. Define them once in
the app's own style module and name them for what they mean.

## Type

- Source Sans 3 for everything including numbers; Source Code Pro only for code.
- Five sizes (11, 12, 13, 15, 20 px) and two weights (400, 600). Reason: more steps read as
  noise, not as hierarchy.
- No uppercase labels, no letter spacing.
- Numbers use tabular figures (set on `body`). Write a negative number with a true minus
  sign (U+2212) in displayed text.
- Number left, unit at the right edge of the field.

## Structure and spacing

- Every single-line element (list row, table row, input, button, option button, status bar)
  has the height `--row`. Section titles and tabs `--row-head`, the top bar `--row-bar`.
  Reason: panels line up and the density is the same in every app.
- Spacing inside a box, between controls and between boxes is 8 px; other distances are
  multiples of 4 px.
- Groups are separated by a border and a fill (`--panel` on `--bg`), section titles sit on a
  filled band. No shadows on anything in the page flow; shadows only on what opens over
  content (menus, dialogs, tooltips, floating viewport cards).
- One corner radius, `--r-sm`. Status pills and switches keep their round shape.

## Controls

| Job | Control |
|-----|---------|
| One of several, few options | joined group: `QBtnToggle`, or `cb.seg` / `cb.seg_btn` |
| Several independent options shown side by side | option buttons: `cb.opt_chip`, text only |
| On / off with a label | check box (`QCheckbox`) or switch (`cb.prop_switch` in `cb.prop_toggle`); the switch sits directly after its label |
| Value | Quasar field, `outlined`; `dense` in panels |
| Status word | pill (`cb.status_chip`, or the app's own pill class) |
| Read-only table | add `cb.table` to the `QMarkupTable` (striped rows, semibold header with a rule) |

Buttons have three ranks:

- main action: solid accent (`QBtn` with `unelevated`, `color="primary"`). One per screen or
  per box.
- normal: outline.
- quiet: flat, with an icon.

In settings areas and side panels prefer quiet, neutral buttons: put `cb.quiet_buttons` on
the container. Outline buttons then get a grey frame and flat buttons grey text.
`cb-sidebar-props` has this built in.

## Accent

The accent (petrol) marks the main action, what is chosen (as a tint with accent text, not
solid), links, and the note box. Check boxes and the on state of a switch are neutral.
Reason: if everything is accent-coloured, the main action is no longer found at a glance.

Green means ok, amber caution, red error. Do not use the accent for a state.

## Icons

Icons where a control has no text (tool dock, top bar) and on quiet buttons. No icons in
front of section titles or inside option buttons.

## What an app may change

The package gives defaults and does not override what an app sets explicitly.

- Tokens can be set on a container or on `:root`, for example `--row`, `--field-row` (height
  of dense fields), `--field-msg` (space kept under a field for its message, default 0).
- A brand colour set on a Quasar component is respected.
- App-specific elements get their own classes in the app's style module, built from the
  tokens.

## Checking

```
python -m cerbsim_ngapp_style.check path/to/app/src
```

lists literal colours, sizes, radii and uppercase rules in an app. It reports, it does not
fail. Mark an intended line with `# style: ok`.
