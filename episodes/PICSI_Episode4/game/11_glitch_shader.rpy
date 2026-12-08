# ==============================================================================
# DYNAMIC GLITCH & RGB SPLIT SHADER FOR REN'PY (V2.2)
# Developed by: GRIMUMU (2026)
#
# LICENSE:
# Free for use in both commercial and non-commercial projects.
# Attribution is required. Please credit "GRIMUMU" in your project.
#
# SUPPORT & SOCIALS:
# - Itch.io:    https://grimumu.itch.io/
# - Instagram:  https://www.instagram.com/grimumu__/
# - X/Twitter:  https://x.com/Grimumu_
# - Patreon:    https://www.patreon.com/cw/Grimumu
#
# ==============================================================================
#
# GPU distortion with a bounded clock and one cached output per instance.
# Features additive emissive blending, procedural WebGL noise, and a modular API.
# Specialized in horror, cyberpunk, and system-error visual effects for Ren'Py.
#
# ==============================================================================
#
# QUICK PRESETS (Legacy V1.0 - Fully Supported):
# ----------------------------------------------
# - at subtle_glitch, normal_glitch, intense_glitch, extreme_glitch
# - at subtle_broken_glitch, normal_broken_glitch, extreme_broken_glitch
# - at crashed_glitch, glitch_static_preset
#
# MODULAR API (V2.0):
# -------------------
# You can now combine 3 dimensions using simple string arguments:
# Syntax: at glitch("Intensity", "ColorPalette", "Fragmentation")
#
# 1. Intensity (Tier):  "subtle", "normal", "intense", "extreme"
# 2. Color (Palette):   "classic" (Red/Blue), "cyberpunk" (Cyan/Pink),
#                       "matrix" (Green), "ghost" (White), "toxic" (Green/Purple)
# 3. Fragmentation:     "thin" (fine lines), "thick" (standard), "huge" (blocks)
#
# Example: show character at glitch("intense", "toxic", "huge")
#
# SPECIALIZED TRANSFORMS:
# -----------------------
# - glitch_static(tier, color, slice, seed=X.X): Freezes the glitch on a specific seed.
# - glitch_hit(tier, color, slice, duration=0.5): Temporary burst effect for combat damage.
# - glitch_off: Stops the effect, including its scheduled updates.
# - Animated transforms accept fps=20 (pattern updates, not global game FPS).
# - cache=True reuses the output until the pattern or source changes.
# - drawable_resolution=False uses game resolution for intermediate textures.
#   Default intermediates are capped at 921600 pixels / 2048 pixels per edge.
#   Large inputs are downsampled, so fine details can soften.
#   Set True to opt into native resolution without this cap (higher cost).
# Performance depends on rendered area and the surrounding scene; benchmark on
# target devices before making mobile or low-end performance claims.
#
# ==============================================================================

init -1 python:
    from functools import partial as _glitch_partial
    import math as _glitch_math

    def _glitch_phase(st, speed, fps):
        # Pure calculation: safe for prediction, rollback and long sessions.
        cadence = min(max(1.0, float(fps)), max(1.0, float(speed)), 30.0)
        frame = int(max(0.0, st) * cadence + 1e-7)
        return (float(int(frame * float(speed) / cadence) % 256),
                max(0.001, (frame + 1) / cadence - st))

    def _calc_glitch_pad(strength, chroma, pad, width=None):
        if pad is not None:
            if isinstance(pad, (tuple, list)) and len(pad) == 4:
                return tuple(max(0, int(x)) for x in pad)
            elif isinstance(pad, (int, float)):
                p = max(0, int(pad))
                return (p, 0, p, 0)
            raise ValueError("glitch pad must be a number or a four-item tuple")
        # Offset bound: main jitter +/-1, micro-jitter +/-0.125, plus chroma.
        # Use the actual source width, not the whole screen for a small sprite.
        width = config.screen_width if width is None else width
        extent = 1.125 * max(0.0, strength) + max(0.0, chroma)
        pad_x = int(_glitch_math.ceil(extent * width)) + (2 if extent else 0)
        return (pad_x, 0, pad_x, 0)

    def _glitch_work_size(width, height):
        # Fixed per-instance intermediate budget; never allocate a frame history.
        scale = min(1.0, 2048.0 / max(1, width), 2048.0 / max(1, height),
                    _glitch_math.sqrt(921600.0 / max(1, width * height)))
        return max(1, int(width * scale)), max(1, int(height * scale))

    class _GlitchInput(renpy.Displayable):
        """Cache the padded/downsampled source independently of pattern ticks."""

        def __init__(self, child, spec, **kwargs):
            super(_GlitchInput, self).__init__(**kwargs)
            self.child, self.spec = child, spec

        def visit(self):
            return [self.child]

        def render(self, width, height, st, at):
            source = renpy.render(self.child, width, height, st, at)
            sw, sh = source.get_size()
            values = GLITCH_TIERS[self.spec[0]]
            left, top, right, bottom = _calc_glitch_pad(
                values["strength"], values["chroma"], self.spec[6], sw)
            pw, ph = sw + left + right, sh + top + bottom
            padded = renpy.Render(pw, ph)
            padded.blit(source, (left, top))
            ww, wh = (pw, ph) if self.spec[8] else _glitch_work_size(pw, ph)
            if (ww, wh) != (pw, ph):
                reduced = renpy.Render(ww, wh)
                reduced.blit(padded, (0, 0))
                reduced.zoom(float(ww) / max(1, pw), float(wh) / max(1, ph))
                return reduced
            return padded

    class _GlitchCached(renpy.Displayable):
        """Render objects/textures belong to Ren'Py's cache, never save data."""

        def __init__(self, child, spec, **kwargs):
            super(_GlitchCached, self).__init__(**kwargs)
            self.child = renpy.easy.displayable(child)
            self.spec = spec
            self.input = _GlitchInput(self.child, spec)

        def visit(self):
            # Source animation invalidation propagates through the render tree.
            return [self.input]

        def get_placement(self):
            return self.child.get_placement()

        def event(self, ev, x, y, st):
            return self.child.event(ev, x, y, st)

        def render(self, width, height, st, at):
            tier, color, slice, seed, fps, duration, pad, cache, drawable = self.spec
            source = renpy.render(self.child, width, height, st, at)
            if duration is not None and st >= duration:
                # No offscreen pass or recurring timer after a hit ends.
                return source

            values = GLITCH_TIERS[tier]
            if seed is None:
                phase, delay = _glitch_phase(st, values["speed"], fps)
                if duration is not None:
                    delay = min(delay, max(0.001, duration - st))
                renpy.redraw(self, delay)
            else:
                phase = float(seed) % 64.0

            sw, sh = source.get_size()
            left, top, right, bottom = _calc_glitch_pad(
                values["strength"], values["chroma"], pad, sw)
            pw, ph = sw + left + right, sh + top + bottom
            if pw <= 0 or ph <= 0:
                return source
            ww, wh = (pw, ph) if drawable else _glitch_work_size(pw, ph)
            padded = renpy.render(self.input, width, height, st, at)

            effect = renpy.Render(ww, wh)
            effect.blit(padded, (0, 0))
            effect.mesh = True
            effect.add_shader("renpy.texture")
            effect.add_shader("custom.glitch")
            effect.add_property("drawable_resolution", drawable)
            effect.add_property("mipmap", False)
            effect.add_property("anisotropic", False)
            # Keep physical displacement independent of transparent padding.
            scale = float(sw) / pw
            for name, value in (
                ("u_glitch_strength", values["strength"] * scale),
                ("u_glitch_density", GLITCH_SLICES[slice]),
                ("u_chroma_strength", values["chroma"] * scale),
                ("u_glitch_rate", values["rate"]),
                ("u_seed", phase),
                ("u_c_base", GLITCH_PALETTES[color][0]),
                ("u_c_shift1", GLITCH_PALETTES[color][1]),
                ("u_c_shift2", GLITCH_PALETTES[color][2]),
            ):
                effect.add_uniform(name, value)

            if cache:
                # Bake the shader output. Subsequent draws sample this texture;
                # no Python-owned Render, screenshots or frame history retained.
                baked = renpy.Render(ww, wh)
                baked.blit(effect, (0, 0))
                baked.mesh = True
                baked.add_shader("renpy.texture")
                baked.add_property("drawable_resolution", drawable)
                baked.add_property("mipmap", False)
                baked.add_property("anisotropic", False)
            else:
                baked = effect

            if (ww, wh) != (pw, ph):
                expanded = renpy.Render(pw, ph)
                expanded.blit(baked, (0, 0))
                expanded.zoom(float(pw) / ww, float(ph) / wh)
                baked = expanded
            result = renpy.Render(sw, sh)
            result.blit(baked, (-left, -top))
            return result

    def _glitch_attach(trans, st, at, spec):
        # Transform copies made by show/ATL receive their own source wrapper.
        if trans.child is not None and not isinstance(trans.child, _GlitchCached):
            trans.set_child(_GlitchCached(trans.child, spec))
        return None

    renpy.register_shader("custom.glitch",
        variables="""
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
        uniform float u_glitch_strength;
        uniform float u_glitch_density;
        uniform float u_chroma_strength;
        uniform float u_glitch_rate;
        uniform float u_seed;
        uniform vec3 u_c_base;
        uniform vec3 u_c_shift1;
        uniform vec3 u_c_shift2;
        """,
        fragment_functions="""
        // Arithmetic hash without trigonometry.
        float hash_fast(vec2 p) {
            vec2 q = fract(p * vec2(123.34, 456.21));
            q += dot(q, q + 45.32);
            return fract(q.x * q.y);
        }

        // Clamped fetch without divergent branching
        vec4 fetch_clamped(sampler2D tex, vec2 uv) {
            float in_bounds = step(0.0, uv.x) * step(uv.x, 1.0) * step(0.0, uv.y) * step(uv.y, 1.0);
            return texture2D(tex, clamp(uv, 0.0, 1.0)) * in_bounds;
        }
        """,
        fragment_300="""
        vec2 uv = v_tex_coord;
        
        // Already quantized once per instance, rather than once per fragment.
        float t = u_seed;
        
        float block_id = floor(uv.y * max(1.0, u_glitch_density));
        float n_block = hash_fast(vec2(block_id, t));
        float is_glitched = step(1.0 - clamp(u_glitch_rate, 0.0, 1.0), n_block);
        
        vec4 final_col;
        
        // Spatial branch: clean bands require just one texture sample.
        if (is_glitched < 0.5) {
            final_col = texture2D(tex0, uv);
        } else {
            float micro_jitter = (hash_fast(vec2(floor(uv.y * u_glitch_density * 3.0), t)) - 0.5) * 0.25;
            float shift = ((hash_fast(vec2(t, block_id + 3.0)) - 0.5) * 2.0 + micro_jitter) * u_glitch_strength;
            float chroma = u_chroma_strength;
            
            vec4 col_base = fetch_clamped(tex0, uv + vec2(shift, 0.0));
            vec4 col_1    = fetch_clamped(tex0, uv + vec2(shift + chroma, 0.0));
            vec4 col_2    = fetch_clamped(tex0, uv + vec2(shift - chroma, 0.0));
            
            // Dynamic RGB matrix: Preserves PMA additivity but with custom colors
            vec3 rgb = col_base.rgb * u_c_base + col_1.rgb * u_c_shift1 + col_2.rgb * u_c_shift2;
            // Bound RGB before caching so external alpha transforms see the
            // same RGBA8 range with or without the extra output texture.
            final_col = vec4(clamp(rgb, 0.0, 1.0), col_base.a);
        }
        
        gl_FragColor = final_col;
        """
    )


# ==============================================================================
# TRANSFORMS & PRESET API
# ==============================================================================

init -1 python:
    # --- Intensity Levels (Strength, Chroma, Rate, Speed) ---
    GLITCH_TIERS = {
        "subtle":  {"strength":0.015, "chroma":0.006, "rate":0.15, "speed":12.0},
        "normal":  {"strength":0.04,  "chroma":0.015, "rate":0.30, "speed":18.0},
        "intense": {"strength":0.08,  "chroma":0.03,  "rate":0.55, "speed":24.0},
        "extreme": {"strength":0.25,  "chroma":0.08,  "rate":0.70, "speed":30.0},
        "crashed": {"strength":0.60,  "chroma":0.20,  "rate":0.95, "speed":5.0},
    }

    # --- Fragmentation (Block thickness / Y-Density) ---
    GLITCH_SLICES = {
        "dust":  150.0,
        "thin":  80.0,  
        "normal": 50.0,
        "thick": 25.0,  
        "huge":  3.5,   
    }

    # --- Color Palettes (Base, Shift 1, Shift 2) ---
    GLITCH_PALETTES = {
        "classic":   ((0.0, 1.0, 0.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0)), # Red and Blue
        "cyberpunk": ((0.0, 0.0, 0.0), (1.0, 0.0, 1.0), (0.0, 1.0, 1.0)), # Magenta and Cyan
        "matrix":    ((0.0, 0.2, 0.0), (0.0, 1.0, 0.0), (0.0, 0.5, 0.0)), # Toxic Greens
        "ghost":     ((0.3, 0.3, 0.3), (0.8, 0.8, 0.8), (0.5, 0.5, 0.5)), # Whites and Grays
        "toxic":     ((0.0, 0.0, 0.0), (0.2, 1.0, 0.2), (0.6, 0.0, 1.0)), # Green and Purple
    }


# --- Main API for Non-Programmers ---

init -1 python:
    def _glitch_transform(tier, color, slice, seed, fps, duration, pad, cache, drawable):
        # Validate once at construction, not once per pixel or rendered frame.
        if tier not in GLITCH_TIERS or color not in GLITCH_PALETTES or slice not in GLITCH_SLICES:
            raise ValueError("Unknown glitch tier, palette or slice")
        fps = float(fps)
        if not _glitch_math.isfinite(fps) or fps <= 0:
            raise ValueError("glitch fps must be finite and greater than zero")
        if seed is not None:
            seed = float(seed)
            if not _glitch_math.isfinite(seed):
                raise ValueError("glitch seed must be finite")
        if duration is not None:
            duration = float(duration)
            if not _glitch_math.isfinite(duration) or duration < 0:
                raise ValueError("glitch duration must be finite and nonnegative")
        pad = None if pad is None else _calc_glitch_pad(0.0, 0.0, pad)
        spec = (tier, color, slice, seed, fps, duration, pad, bool(cache), bool(drawable))
        return Transform(function=_glitch_partial(_glitch_attach, spec=spec),
                        mesh=False, shader=None, mesh_pad=(0, 0, 0, 0))

    def glitch(tier="normal", color="classic", slice="thick", pad=None, fps=20,
                    cache=True, drawable_resolution=False):
        return _glitch_transform(tier, color, slice, None, fps, None, pad, cache, drawable_resolution)

    def glitch_static(tier="normal", color="classic", slice="thick", seed=1.0, pad=None,
                    cache=True, drawable_resolution=False):
        return _glitch_transform(tier, color, slice, seed, 20, None, pad, cache, drawable_resolution)

    def glitch_hit(tier="intense", color="classic", slice="thick", duration=0.25, pad=None,
                    fps=20, cache=True, drawable_resolution=False):
        return _glitch_transform(tier, color, slice, None, fps, duration, pad, cache, drawable_resolution)

transform glitch_off:
    shader None
    mesh False
    mesh_pad (0, 0, 0, 0)

# ==============================================================================
# BACKWARD COMPATIBILITY (LEGACY V1 PRESETS)
# ==============================================================================
init -1 python:
    glitch_static_preset = glitch_static("normal", "classic", "thick")
    subtle_glitch = glitch("subtle", "classic", "thick")
    normal_glitch = glitch("normal", "classic", "thick")
    intense_glitch = glitch("intense", "classic", "thick")
    extreme_glitch = glitch("extreme", "classic", "thick")
    subtle_broken_glitch = glitch("subtle", "classic", "thin")
    normal_broken_glitch = glitch("normal", "classic", "thin")
    intense_broken_glitch = glitch("intense", "classic", "thin")
    extreme_broken_glitch = glitch("extreme", "classic", "thin")
    crashed_glitch = glitch("extreme", "classic", "huge")
