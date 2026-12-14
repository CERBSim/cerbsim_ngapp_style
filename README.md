# cerbsim_ngapp_style

CERBSim design system for ngapp: palette, light and dark tokens as CSS custom properties,
the fonts (Source Sans 3, Source Code Pro, shipped under the SIL OFL), Quasar brand mapping
and component classes.

```python
import cerbsim_ngapp_style as cb
cb.install(app)          # once after App.__init__
bar.ui_class = cb.app_bar
```

- `src/cerbsim_ngapp_style/STYLE.md`: the style guide (defaults for apps and for AI agents)
- `src/cerbsim_ngapp_style/CLASSES.md`: class reference, regenerate with
  `python -m cerbsim_ngapp_style.reference > src/cerbsim_ngapp_style/CLASSES.md`
- `python -m cerbsim_ngapp_style.check <path>`: report literal style values in an app

Only depends on `ngapp`, so it is usable in pyodide frontends.
