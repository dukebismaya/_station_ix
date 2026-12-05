## ============================================================================
## STATION IX — Optimized Multi-Plane Parallax & 6 Distinct Single-Pass GLSL Shaders
## Tuned for 60fps smoothness on integrated GPUs (AMD Vega 8 / 256 MB VRAM):
##   * NEVER stack two `mesh True` shaders on the same displayable.
##   * Smart mouse-idle sleep cuts redraw CPU/GPU load by ~75% when stationary.
## ============================================================================

default persistent.enable_3d_fx = True

init -5 python:

    ## ------------------------------------------------------------------------
    ## 1. GLSL Shader: Real-Time Chromatic Glitch & Electric Signal Tear
    ##    (Blackout Shatter, Sub-Deck 0 Signal Shock, Signal Tuner, Splashscreen)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.glitch", glsl=100, variables="""
        uniform sampler2D tex0;
        uniform float u_time;
        uniform float u_glitch_strength;
        uniform float u_glitch_rgb;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions="""
        float s9_hash(float n) {
            return fract(sin(n) * 43758.5453123);
        }
    """, fragment_300="""
        if (u_glitch_strength > 0.001) {
            vec2 uv = v_tex_coord;
            float t_step = floor(u_time * 16.0);
            float band = floor(uv.y * 24.0);
            float n_band = s9_hash(band + t_step * 17.3);

            float tear = 0.0;
            if (n_band > (1.0 - 0.32 * clamp(u_glitch_strength, 0.0, 1.0))) {
                tear = (n_band - 0.5) * 0.060 * u_glitch_strength;
            }

            float jitter = (s9_hash(t_step * 3.7 + floor(uv.y * 80.0)) - 0.5) * 0.010 * u_glitch_strength;
            float rgb_shift = u_glitch_rgb * u_glitch_strength;

            vec2 uv_r = vec2(clamp(uv.x + tear + jitter + rgb_shift, 0.001, 0.999), clamp(uv.y, 0.001, 0.999));
            vec2 uv_g = vec2(clamp(uv.x + tear + jitter, 0.001, 0.999), clamp(uv.y, 0.001, 0.999));
            vec2 uv_b = vec2(clamp(uv.x + tear + jitter - rgb_shift, 0.001, 0.999), clamp(uv.y, 0.001, 0.999));

            vec4 samp_r = texture2D(tex0, uv_r);
            vec4 samp_g = texture2D(tex0, uv_g);
            vec4 samp_b = texture2D(tex0, uv_b);

            float scan = 1.0 - 0.14 * u_glitch_strength * (0.5 + 0.5 * sin(uv.y * 380.0 + u_time * 22.0));
            float snow = (s9_hash(uv.x * 191.0 + uv.y * 733.0 + t_step * 11.0) - 0.5) * 0.09 * u_glitch_strength;

            float a = samp_g.a;
            vec3 rgb = vec3(samp_r.r, samp_g.g, samp_b.b) * scan + snow * a;
            gl_FragColor = vec4(clamp(rgb, 0.0, 1.0), a);
        }
    """)

    ## ------------------------------------------------------------------------
    ## 2. GLSL Shader: Lightweight Cinematic Grade (Vignette, Bloom Lift, Tint)
    ##    (Static single-texture sample — ultra-fast for BGs & Main Menu)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.cinematic_grade", glsl=100, variables="""
        uniform float u_time;
        uniform float u_vignette;
        uniform float u_bloom;
        uniform vec3 u_tint;
        uniform float u_grain;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        vec4 col = gl_FragColor;
        float a = col.a;
        if (a > 0.001) {
            float luma = dot(col.rgb, vec3(0.2126, 0.7152, 0.0722));
            float highlight = max(0.0, luma - 0.60) * u_bloom;
            vec3 graded = col.rgb * u_tint + vec3(highlight * 0.55) * a;
            float dist = length(v_tex_coord - vec2(0.5, 0.5)) * 1.4142;
            float vig = 1.0 - smoothstep(0.45, 1.08, dist) * u_vignette;
            gl_FragColor = vec4(clamp(graded * vig, 0.0, 1.0), a);
        }
    """)

    ## ------------------------------------------------------------------------
    ## 3. GLSL Shader: Holographic Specular Sweep (Map & Terminal Panels)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.holo_scan", glsl=100, variables="""
        uniform float u_time;
        uniform float u_holo_alpha;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        vec4 col = gl_FragColor;
        float a = col.a;
        if (a > 0.001 && u_holo_alpha > 0.001) {
            float sweep_pos = fract(u_time * 0.16) * 2.4 - 0.7;
            float diag = (v_tex_coord.x * 0.65 + v_tex_coord.y * 0.35);
            float band = exp(-pow((diag - sweep_pos) * 11.0, 2.0));
            vec3 sheen = vec3(0.18, 0.92, 0.84) * band * u_holo_alpha * a;
            gl_FragColor = vec4(clamp(col.rgb + sheen, 0.0, 1.0), a);
        }
    """)

    ## ------------------------------------------------------------------------
    ## 4. GLSL Shader: Deep-Space Nebula & Glittering Star Void (Alt Main Menu)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.deep_space_void", glsl=100, variables="""
        uniform float u_time;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions="""
        float s9_h21(vec2 p) {
            p = fract(p * vec2(123.34, 456.21));
            p += dot(p, p + 45.32);
            return fract(p.x * p.y);
        }
        float s9_star_layer(vec2 uv, float scale, float t, float drift_x, float drift_y) {
            vec2 p = uv * scale + vec2(t * drift_x, t * drift_y);
            vec2 id = floor(p);
            vec2 gv = fract(p) - vec2(0.5, 0.5);
            float n = s9_h21(id);
            if (n < 0.86) {
                return 0.0;
            }
            vec2 offs = vec2(fract(n * 19.3) - 0.5, fract(n * 47.7) - 0.5) * 0.62;
            vec2 d = gv - offs;
            float dist = length(d);
            float core = smoothstep(0.11, 0.0, dist);
            float twinkle = 0.45 + 0.55 * sin(t * (2.2 + fract(n * 31.0) * 3.8) + n * 62.8);
            float glint = 0.0;
            if (n > 0.955) {
                float spike_x = exp(-abs(d.y) * 58.0) * exp(-abs(d.x) * 9.0);
                float spike_y = exp(-abs(d.x) * 58.0) * exp(-abs(d.y) * 9.0);
                glint = (spike_x + spike_y) * twinkle * 0.95;
            }
            return (core * twinkle * 1.15 + glint) * smoothstep(0.86, 0.99, n);
        }
    """, fragment_300="""
        vec2 uv = v_tex_coord;
        vec2 aspect_uv = vec2(uv.x * 1.7777, uv.y);

        vec3 col = vec3(0.010, 0.018, 0.036);
        float n1 = sin(aspect_uv.x * 2.4 + u_time * 0.06 + cos(aspect_uv.y * 3.1 - u_time * 0.04));
        float n2 = cos(aspect_uv.y * 2.8 - aspect_uv.x * 1.6 + u_time * 0.05);
        float mist = clamp((n1 * 0.5 + 0.5) * (n2 * 0.5 + 0.5), 0.0, 1.0);
        float band = exp(-pow((uv.y - 0.42 + (uv.x - 0.5) * 0.35) * 2.6, 2.0));

        col += vec3(0.015, 0.085, 0.115) * mist * band * 0.85;
        col += vec3(0.075, 0.045, 0.095) * (1.0 - mist) * band * 0.45;
        col += vec3(0.095, 0.062, 0.028) * pow(mist, 3.0) * smoothstep(0.35, 1.0, uv.x) * 0.48;

        float s_far = s9_star_layer(aspect_uv, 26.0, u_time, 0.14, 0.02);
        float s_near = s9_star_layer(aspect_uv + vec2(3.7, 1.9), 15.0, u_time, 0.34, 0.05);

        col += vec3(0.70, 0.88, 1.0) * s_far * 0.72;
        col += vec3(0.82, 1.0, 0.96) * s_near * 1.05;

        float vig = 1.0 - smoothstep(0.45, 1.15, length(uv - vec2(0.5, 0.5)) * 1.4142) * 0.45;
        gl_FragColor = vec4(clamp(col * vig, 0.0, 1.0), 1.0);
    """)

    ## ------------------------------------------------------------------------
    ## 5. CG SIGNATURE A — Specimen Zero Crystal Bio-Resonance Shockwave
    ##    (Expanding iridescent cyan-violet refractive rings!)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.resonance_wave", glsl=100, variables="""
        uniform sampler2D tex0;
        uniform float u_time;
        uniform float u_wave_strength;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        if (u_wave_strength > 0.001) {
            vec2 uv = v_tex_coord;
            vec2 centered = uv - vec2(0.5, 0.5);
            float dist = length(centered);
            float wave = sin(dist * 24.0 - u_time * 7.42) * exp(-dist * 1.6);
            vec2 dir = centered / max(0.001, dist);
            vec2 offset = dir * wave * 0.013 * u_wave_strength;

            vec2 uv_r = clamp(uv + offset * 1.30, 0.001, 0.999);
            vec2 uv_g = clamp(uv + offset, 0.001, 0.999);
            vec2 uv_b = clamp(uv + offset * 0.68, 0.001, 0.999);

            vec4 sr = texture2D(tex0, uv_r);
            vec4 sg = texture2D(tex0, uv_g);
            vec4 sb = texture2D(tex0, uv_b);

            float pulse = max(0.0, wave) * u_wave_strength;
            vec3 prism = vec3(0.14, 0.85, 0.98) * pulse * 0.28 + vec3(0.45, 0.12, 0.85) * max(0.0, -wave) * u_wave_strength * 0.16;
            vec3 rgb = vec3(sr.r, sg.g, sb.b) + prism * sg.a;
            gl_FragColor = vec4(clamp(rgb, 0.0, 1.0), sg.a);
        }
    """)

    ## ------------------------------------------------------------------------
    ## 6. CG SIGNATURE B — Gritty Action / Brawl / Gunpoint Bleach-Bypass Noir
    ##    (Pulsing crimson peripheral adrenaline heartbeat + sharp edge chroma)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.adrenaline_noir", glsl=100, variables="""
        uniform sampler2D tex0;
        uniform float u_time;
        uniform float u_intensity;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        if (u_intensity > 0.001) {
            vec2 uv = v_tex_coord;
            vec2 centered = uv - vec2(0.5, 0.5);
            float edge = length(centered);
            float beat = 0.65 + 0.35 * sin(u_time * 4.8);
            float ca = edge * 0.011 * u_intensity * beat;

            vec4 sr = texture2D(tex0, clamp(uv + vec2(ca, 0.0), 0.001, 0.999));
            vec4 sg = texture2D(tex0, uv);
            vec4 sb = texture2D(tex0, clamp(uv - vec2(ca, 0.0), 0.001, 0.999));
            vec3 rgb = vec3(sr.r, sg.g, sb.b);

            // Gritty high-contrast cinema bleach-bypass punch
            float luma = dot(rgb, vec3(0.2126, 0.7152, 0.0722));
            rgb = mix(rgb, vec3(luma), 0.18 * u_intensity);
            rgb = (rgb - vec3(0.5)) * (1.0 + 0.22 * u_intensity) + vec3(0.5);

            // Pulsing crimson adrenaline rim around corners
            float rim = smoothstep(0.38, 1.02, edge * 1.4142);
            vec3 vig_col = mix(rgb, rgb * vec3(1.18, 0.62, 0.66), rim * 0.55 * u_intensity * beat);
            vig_col *= (1.0 - rim * 0.38 * u_intensity);
            gl_FragColor = vec4(clamp(vig_col, 0.0, 1.0), sg.a);
        }
    """)

    ## ------------------------------------------------------------------------
    ## 7. CG SIGNATURE C — Industrial Thermal Steam & Plasma Welding Heat Haze
    ##    (Rising vertical heat convection ripples + fiery highlight flicker)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.thermal_haze", glsl=100, variables="""
        uniform sampler2D tex0;
        uniform float u_time;
        uniform float u_heat;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        if (u_heat > 0.001) {
            vec2 uv = v_tex_coord;
            // Rising heat-shimmer waves drifting upward
            float ripple_x = sin(uv.y * 28.0 + u_time * 5.2 + sin(uv.x * 9.0) * 1.5) * 0.0032 * u_heat;
            float ripple_y = cos(uv.x * 20.0 + u_time * 3.8) * 0.0014 * u_heat;
            vec2 huv = clamp(uv + vec2(ripple_x, ripple_y), 0.001, 0.999);
            vec4 col = texture2D(tex0, huv);

            // Flickering plasma / furnace highlight boost
            float luma = dot(col.rgb, vec3(0.2126, 0.7152, 0.0722));
            float flicker = 0.6 + 0.4 * sin(u_time * 11.5) * cos(u_time * 4.3);
            float hot = smoothstep(0.58, 0.98, luma) * u_heat * flicker;
            vec3 rgb = col.rgb + vec3(0.32, 0.42, 0.55) * hot * 0.35;

            float vig = 1.0 - smoothstep(0.46, 1.10, length(uv - vec2(0.5, 0.5)) * 1.4142) * 0.32;
            gl_FragColor = vec4(clamp(rgb * vig, 0.0, 1.0), col.a);
        }
    """)

    ## ------------------------------------------------------------------------
    ## 8. CG SIGNATURE D — Cryo-Horror Sweeping Flashlight Cone & Frost Glint
    ##    (Wavering flashlight beam illuminating dark blood/frost clue CG!)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.flashlight_beam", glsl=100, variables="""
        uniform float u_time;
        uniform float u_beam_strength;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        if (u_beam_strength > 0.001) {
            vec2 uv = v_tex_coord;
            vec4 col = gl_FragColor;
            // Subtle handheld flashlight drift across the focal point
            vec2 beam_c = vec2(0.50 + 0.055 * sin(u_time * 0.9), 0.54 + 0.040 * cos(u_time * 1.25));
            float d = length((uv - beam_c) * vec2(1.35, 1.0));
            float spot = 1.0 - smoothstep(0.18, 0.78, d);
            float flicker = 0.94 + 0.06 * sin(u_time * 14.0);

            // Cold cryo-blue outer shadow vs crisp illuminated flashlight pool
            vec3 dark_cold = col.rgb * vec3(0.42, 0.52, 0.64);
            vec3 lit = col.rgb * vec3(1.12, 1.15, 1.18) * flicker;
            vec3 rgb = mix(dark_cold, lit, clamp(spot * 1.15, 0.0, 1.0));
            gl_FragColor = vec4(clamp(rgb, 0.0, 1.0), col.a);
        }
    """)

    ## ------------------------------------------------------------------------
    ## 9. CG SIGNATURE E — Dual-Profile Romance Anamorphic Bloom
    ##    (u_warmth > 0.5 = Elena Golden Amber Glow; u_warmth < 0.5 = Kira Neo-Noir)
    ## ------------------------------------------------------------------------
    renpy.register_shader("station9.romance_bloom", glsl=100, variables="""
        uniform sampler2D tex0;
        uniform float u_time;
        uniform float u_bloom_amt;
        uniform float u_warmth;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        if (u_bloom_amt > 0.001) {
            vec2 uv = v_tex_coord;
            vec4 base = gl_FragColor;
            float breathe = 0.85 + 0.15 * sin(u_time * 1.15);
            vec4 s1 = texture2D(tex0, clamp(uv + vec2(0.005, 0.002), 0.001, 0.999));
            vec4 s2 = texture2D(tex0, clamp(uv - vec2(0.005, 0.002), 0.001, 0.999));
            vec3 soft = (s1.rgb + s2.rgb) * 0.5;
            float luma = dot(soft, vec3(0.2126, 0.7152, 0.0722));
            vec3 glow = soft * smoothstep(0.45, 0.94, luma) * u_bloom_amt * 0.52 * breathe;

            // Golden amber intimacy (Elena) vs sultry crimson-indigo noir (Kira)
            vec3 elena_tint = vec3(1.07, 1.02, 0.93);
            vec3 kira_tint = vec3(1.04, 0.95, 1.05);
            vec3 mood_tint = mix(kira_tint, elena_tint, clamp(u_warmth, 0.0, 1.0));

            float vig = 1.0 - smoothstep(0.45, 1.08, length(uv - vec2(0.5, 0.5)) * 1.4142) * 0.34;
            gl_FragColor = vec4(clamp((base.rgb + glow) * mood_tint * vig, 0.0, 1.0), base.a);
        }
    """)

init python:

    class Parallax3DCallback(object):
        """Top-level picklable ATL callback with smart mouse-idle sleep:
        runs at 50fps while cursor moves, drops to ~12fps idle when cursor stops
        to save CPU/GPU on integrated graphics (zero global cache, zero leaks)."""
        def __init__(self, move_x=16.0, move_y=8.0):
            self.move_x = float(move_x)
            self.move_y = float(move_y)
            self.cur_x = 0.0
            self.cur_y = 0.0

        def __call__(self, trans, st, at):
            if not getattr(persistent, "enable_3d_fx", True):
                trans.matrixtransform = None
                return 0.30

            mx, my = renpy.get_mouse_pos()
            sw = max(1.0, float(config.screen_width))
            sh = max(1.0, float(config.screen_height))
            tx = max(-1.0, min(1.0, (mx / sw - 0.5) * 2.0))
            ty = max(-1.0, min(1.0, (my / sh - 0.5) * 2.0))

            if st < 0.03:
                self.cur_x = tx
                self.cur_y = ty
            else:
                self.cur_x += (tx - self.cur_x) * 0.16
                self.cur_y += (ty - self.cur_y) * 0.16

            px = self.cur_x * self.move_x
            py = self.cur_y * self.move_y
            trans.matrixtransform = OffsetMatrix(px, py, 0.0)

            # Smart idle throttle: when damped cursor has settled, poll gently
            if abs(tx - self.cur_x) < 0.002 and abs(ty - self.cur_y) < 0.002:
                return 0.08
            return 0.02

    def make_parallax_3d(move_x=16.0, move_y=8.0, tilt_x=0.0, tilt_y=0.0, z_shift=0.0):
        return Parallax3DCallback(move_x, move_y)

## ============================================================================
## Reusable Multi-Plane Parallax & Distinct Single-Pass CG Shader Transforms
## ============================================================================

transform parallax_bg:
    subpixel True
    function make_parallax_3d(-16.0, -8.0)

transform parallax_cg:
    subpixel True
    function make_parallax_3d(-14.0, -7.0)

transform parallax_char:
    subpixel True
    function make_parallax_3d(12.0, 5.0)

transform parallax_fg:
    subpixel True
    function make_parallax_3d(26.0, 12.0)

## Real-time chromatic shock glitch burst (Blackout, Sub-Deck 0 Ping, Splashscreen)
transform vfx_glitch_burst:
    mesh True
    shader "station9.glitch"
    u_glitch_rgb 0.018
    u_glitch_strength (0.88 if persistent.enable_3d_fx else 0.0)
    easeout 0.24 u_glitch_strength (0.40 if persistent.enable_3d_fx else 0.0)
    easeout 0.50 u_glitch_strength (0.06 if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.06
        repeat

## Continuous live glitch shader (Signal Tuner oscilloscope & static payload)
transform vfx_glitch_live(strength=0.30):
    mesh True
    shader "station9.glitch"
    u_glitch_rgb 0.012
    u_glitch_strength (strength if persistent.enable_3d_fx else 0.0)

## Lightweight single-pass cinematic grade (no continuous redraw loop!)
transform vfx_cinematic_grade(vignette=0.22, bloom=0.18, grain=0.0):
    mesh True
    shader "station9.cinematic_grade"
    u_vignette (vignette if persistent.enable_3d_fx else 0.0)
    u_bloom (bloom if persistent.enable_3d_fx else 0.0)
    u_tint (1.0, 1.0, 1.0)
    u_grain 0.0

## Holographic glass sweep for Station Map
transform vfx_holo_panel(alpha_amt=0.20):
    mesh True
    shader "station9.holo_scan"
    u_holo_alpha (alpha_amt if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.05
        repeat

## Deep-Space Nebula & Glittering Star Void (Alternative Main Menu)
transform vfx_deep_space_void:
    mesh True
    shader "station9.deep_space_void"
    block:
        pause 0.04
        repeat

## DISTINCT CG EFFECT 1: Specimen Zero Bio-Resonance Crystal Shockwave
## Cadence tuned to 0.08s so GPU fragment shaders never starve dialogue text reveal
transform vfx_resonance_pulse:
    mesh True
    shader "station9.resonance_wave"
    u_wave_strength (0.95 if persistent.enable_3d_fx else 0.0)
    easeout 0.85 u_wave_strength (0.34 if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.08
        repeat

transform vfx_resonance_ambient(strength=0.24):
    mesh True
    shader "station9.resonance_wave"
    u_wave_strength (strength if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.085
        repeat

## DISTINCT CG EFFECT 2: Adrenaline Noir / Riot Brawl / Gunpoint Standoff
transform vfx_action_grit(intensity=0.78):
    mesh True
    shader "station9.adrenaline_noir"
    u_intensity (intensity if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.08
        repeat

## DISTINCT CG EFFECT 3: Industrial Thermal Steam & Plasma Weld Heat Haze
transform vfx_thermal_steam(heat=0.85):
    mesh True
    shader "station9.thermal_haze"
    u_heat (heat if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.075
        repeat

## DISTINCT CG EFFECT 4: Cryo-Horror Sweeping Flashlight Beam
transform vfx_cryo_flashlight(strength=1.0):
    mesh True
    shader "station9.flashlight_beam"
    u_beam_strength (strength if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.08
        repeat

## DISTINCT CG EFFECT 5 & 6: Elena Golden Warm Bloom vs. Kira Sultry Neo-Noir Bloom
transform vfx_romance_bloom(bloom=0.65, warmth=0.85):
    mesh True
    shader "station9.romance_bloom"
    u_bloom_amt (bloom if persistent.enable_3d_fx else 0.0)
    u_warmth (warmth if persistent.enable_3d_fx else 0.0)
    block:
        pause 0.09
        repeat

## Theme-Matched Orbital Warp & Chromatic Lock-In Transition (Main Menu -> New Mission)
transform menu_to_game_warp(old_widget, new_widget):
    delay 0.85
    contains:
        old_widget
        subpixel True
        xalign 0.5
        yalign 0.5
        mesh True
        shader "station9.glitch"
        u_glitch_rgb 0.024
        u_glitch_strength 0.0
        zoom 1.0
        alpha 1.0
        parallel:
            easein_cubic 0.45 zoom 1.24
        parallel:
            easein 0.38 u_glitch_strength (0.88 if persistent.enable_3d_fx else 0.0)
        parallel:
            pause 0.16
            easein_quad 0.30 alpha 0.0
    contains:
        new_widget
        subpixel True
        xalign 0.5
        yalign 0.5
        mesh True
        shader "station9.glitch"
        u_glitch_rgb 0.020
        u_glitch_strength (0.65 if persistent.enable_3d_fx else 0.0)
        zoom 1.09
        alpha 0.0
        pause 0.32
        parallel:
            easeout_cubic 0.50 zoom 1.0
        parallel:
            easeout_quad 0.44 alpha 1.0
        parallel:
            easeout 0.50 u_glitch_strength 0.0

define config.main_game_transition = menu_to_game_warp

## ============================================================================
## Orbital Tactical Glitch-Shutter Transitions (Gameplay <-> Pause/System Menu)
## Replaces generic dissolve with a crisp Station IX HUD lock-in feel!
## ============================================================================
transform station9_menu_enter(old_widget, new_widget):
    delay 0.28
    contains:
        old_widget
        subpixel True
        xalign 0.5
        yalign 0.5
        mesh True
        shader "station9.glitch"
        u_glitch_rgb 0.014
        u_glitch_strength 0.0
        zoom 1.0
        alpha 1.0
        parallel:
            easein_cubic 0.18 zoom 1.025
        parallel:
            easein 0.14 u_glitch_strength (0.42 if persistent.enable_3d_fx else 0.0)
        parallel:
            easein_quad 0.20 alpha 0.0
    contains:
        new_widget
        subpixel True
        xalign 0.5
        yalign 0.5
        mesh True
        shader "station9.glitch"
        u_glitch_rgb 0.012
        u_glitch_strength (0.34 if persistent.enable_3d_fx else 0.0)
        xoffset -28
        alpha 0.0
        pause 0.06
        parallel:
            easeout_cubic 0.22 xoffset 0
        parallel:
            easeout_quad 0.20 alpha 1.0
        parallel:
            easeout 0.22 u_glitch_strength 0.0

transform station9_menu_exit(old_widget, new_widget):
    delay 0.24
    contains:
        old_widget
        subpixel True
        xalign 0.5
        yalign 0.5
        mesh True
        shader "station9.glitch"
        u_glitch_rgb 0.012
        u_glitch_strength 0.0
        xoffset 0
        alpha 1.0
        parallel:
            easein_cubic 0.18 xoffset -24
        parallel:
            easein 0.14 u_glitch_strength (0.32 if persistent.enable_3d_fx else 0.0)
        parallel:
            easein_quad 0.18 alpha 0.0
    contains:
        new_widget
        subpixel True
        xalign 0.5
        yalign 0.5
        zoom 1.02
        alpha 0.0
        pause 0.05
        parallel:
            easeout_cubic 0.19 zoom 1.0
        parallel:
            easeout_quad 0.18 alpha 1.0

transform station9_intra_slide(old_widget, new_widget):
    delay 0.16
    contains:
        old_widget
        subpixel True
        alpha 1.0
        easein_quad 0.12 alpha 0.0
    contains:
        new_widget
        subpixel True
        xoffset 18
        alpha 0.0
        parallel:
            easeout_cubic 0.16 xoffset 0
        parallel:
            easeout_quad 0.15 alpha 1.0

define config.enter_transition = station9_menu_enter
define config.exit_transition = station9_menu_exit
define config.intra_transition = station9_intra_slide
