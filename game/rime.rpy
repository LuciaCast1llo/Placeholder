# Stationary two-pixel grain, cut ice and a dusting of frost. Work in panel
# coordinates so the pattern follows moving cards and never crawls over text.
init -4 python:
    renpy.register_shader("courtyard.rime", variables="""
        uniform vec2 u_model_size;
        in vec4 a_position;
        out vec2 v_rime_pos;
    """, vertex_300="""
        v_rime_pos = a_position.xy;
    """, fragment_functions="""
        float rime_hash(vec2 p) {
            vec3 q = fract(p.xyx * vec3(.1031,.1030,.0973));
            q += dot(q, q.yzx + 33.33);
            return fract((q.x + q.y) * q.z);
        }
    """, fragment_300="""
        vec2 size = max(u_model_size,vec2(1.0));
        vec2 px = floor(v_rime_pos * .5);
        vec2 p = px*2.0 + 1.0;
        vec2 d = min(p,size-p);
        float edge = min(d.x,d.y);
        float grain = rime_hash(px);
        float check = mod(px.x+px.y,2.0);
        float large = smoothstep(70.0,230.0,min(size.x,size.y));
        float corner = 1.0-smoothstep(0.0,58.0+large*192.0,d.x*.7+d.y);
        float haze = (1.0-smoothstep(0.0,42.0,edge))*large;
        float cut = p.x + p.y*.68;
        float facet = rime_hash(vec2(floor(cut/42.0),floor((p.x-p.y*1.6)/138.0)));
        float sheen = corner*(.24+.76*facet)+.16*haze;
        float ice = step(grain, sheen*.31 + .014*haze);
        float dust = step(.993,grain)*(.16+.84*corner);
        float tone = (grain-.5)*.043 + (check-.5)*.012
                   + (.5-p.y/size.y)*.042 + sheen*.115
                   + ice*(.055+.16*check) + dust*.42;
        vec3 base = fragment_color.rgb;
        float dark = 1.0-smoothstep(.35,.8,base.r);
        vec3 tint = mix(vec3(1.,.89,.76),vec3(.60,.83,1.),dark);
        fragment_color.rgb = clamp(base + tint*tone*fragment_color.a*(.6+.4*dark),
                                   vec3(0.),vec3(fragment_color.a));
    """)

    def rime(surface):
        return Transform(Solid(surface) if isinstance(surface, str) else surface,
                         mesh=True, shader="courtyard.rime")
