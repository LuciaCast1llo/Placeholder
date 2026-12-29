# The background is shared by the title screen and its submenus.
init -3 python:
    renpy.register_shader("courtyard.mist", variables="""
        uniform float u_mist_time;
        uniform float u_court_width;
        uniform vec2 u_model_size;
        in vec4 a_position;
        out vec2 v_court;
    """, vertex_300="""
        v_court = a_position.xy / u_model_size;
        v_court.x = .5 + (v_court.x-.5)*u_court_width;
    """, fragment_functions="""
        float court_hash(vec2 p) {
            vec3 q = fract(p.xyx * vec3(.1031,.1030,.0973));
            q += dot(q, q.yzx + 33.33);
            return fract((q.x + q.y) * q.z);
        }
        float court_noise(vec2 p) {
            vec2 i = floor(p), f = fract(p);
            f = f*f*(3.0-2.0*f);
            return mix(mix(court_hash(i), court_hash(i+vec2(1,0)), f.x),
                       mix(court_hash(i+vec2(0,1)), court_hash(i+vec2(1,1)), f.x), f.y);
        }
    """, fragment_300="""
        float t = u_mist_time;
        // Uneven intervals of still, clear air between banks of mist.
        float phase = t*.165 + .44*sin(t*.071) - 1.15;
        float bank = smoothstep(-.30,.94,sin(phase - v_court.x*1.35));
        vec2 p = v_court * vec2(4.6,13.0);
        float n = .56*court_noise(p-vec2(t*.103,0.0))
                + .30*court_noise(p*2.15-vec2(t*.26,t*.025))
                + .14*court_noise(p*4.8-vec2(t*.42,0.0));
        float h = v_court.y + .115*(n-.5);
        // Keep the near tree, lamp, scarf and the menu out of the fog.
        float depth = smoothstep(.10,.36,v_court.x)*(1.0-smoothstep(.64,.95,v_court.x));
        float ceiling = smoothstep(.28,.61,h);
        float floorY = .85 - .24*smoothstep(.58,.78,v_court.x);
        float density = bank*depth*ceiling*(1.0-smoothstep(floorY-.13,floorY,h));
        float mist = density*(.12+.40*n);
        fragment_color.rgb = mix(fragment_color.rgb,vec3(.62,.75,.84),mist);
    """)

    class CourtyardWeather(renpy.Displayable):
        def __init__(self):
            super().__init__()
            import random
            rng = random.Random(2481)
            w, h = config.screen_width, config.screen_height
            self.scene_width = max(w, round(h * 1672 / 941))
            self.scene = Transform("gui/courtyard.png", xysize=(self.scene_width,h), nearest=True)
            self.flakes = []
            self.sprites = []
            # Size, count, speed, sway, opacity. Near flakes fall faster.
            for size, count, speed, sway, opacity in (
                (2, 118, 18, 5, .47), (3, 70, 31, 10, .65),
                (4, 33, 45, 16, .79), (6, 9, 60, 23, .70)):
                start = len(self.sprites)
                for color in ("#d5e8ff", "#fff1ce"):
                    for level in range(1, 6):
                        self.sprites.append(Solid(color + "%02x" % int(255*opacity*level/5),
                                                  xysize=(size,size)))
                for i in range(count):
                    self.flakes.append((start, rng.uniform(0,1920), rng.uniform(0,h+20),
                        speed*rng.uniform(.78,1.22), sway*rng.uniform(.6,1.3),
                        rng.uniform(0,6.283), rng.uniform(.52,1.13)))

        def visit(self):
            return [self.scene] + self.sprites

        def render(self, width, height, st, at):
            from math import sin
            w, h = config.screen_width, config.screen_height
            rv = renpy.Render(w,h)
            landscape = renpy.Render(w,h)
            # Crop the backdrop only. The lamp light and mist follow image coordinates.
            left = (self.scene_width-w)//2
            bg = renpy.render(self.scene,self.scene_width,h,st,at)
            landscape.blit(bg.subsurface((left,0,w,h)),(0,0))
            landscape.mesh = True
            landscape.add_shader("renpy.texture")
            landscape.add_shader("courtyard.mist")
            landscape.add_uniform("u_mist_time", float(st))
            landscape.add_uniform("u_court_width", float(w)/self.scene_width)
            rv.blit(landscape,(0,0))
            sprites = [renpy.render(s,w,h,st,at) for s in self.sprites]
            breeze = 1.35*sin(.24*st) + .42*sin(.53*st)
            for base, x0, y0, speed, sway, phase, freq in self.flakes:
                a = st*freq + phase
                y = (y0 + st*speed + 2.4*sin(a*.8)) % (h+20) - 10
                x = (x0 + st*3 + sway*(breeze + sin(a) + .32*sin(a*1.71))) % 1940 - 10
                # Far flakes dissolve into the snow before reaching the foreground.
                fade = min(1., max(0., (.72 + base*.009 - y/h)*10))
                level = round(fade*(4.1 + .85*sin(a*1.47)))
                if level:
                    lx, ly = (x+left)*1920/self.scene_width, y*1080/h
                    lit = 195 < ly < 900 and abs(lx-1450) < 44 + (ly-195)*.29
                    rv.subpixel_blit(sprites[base + (5 if lit else 0) + level-1], (x,y))
            renpy.redraw(self, 1./40)
            return rv
