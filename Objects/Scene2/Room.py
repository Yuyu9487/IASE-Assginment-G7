"""
Room - Scene2's walk-in room: Floor.jpg on the floor, Wall.jpg on the walls, and windows that
swap Window1 / Window2 so the clouds seem to move. A small graphics-card program finds, for each
pixel, which wall / floor it looks at, so the pictures stay in perspective while you walk.
"""
import arcade
from arcade.gl import geometry
from PIL import Image

from Objects.Scene2.Common import trim

PIC = "Assets/Scene2_Object/"
WINDOW_SWAP = 0.5          # seconds before the window picture swaps

VERTEX = """#version 330
uniform WindowBlock { mat4 projection; mat4 view; } window;
in vec2 in_vert;  out vec2 p;
void main() { p = in_vert;  gl_Position = window.projection * window.view * vec4(in_vert, 0, 1); }
"""
# numbers match Scene2: FOCAL 500, HORIZON 260, room half width 450, depth 1400, ceiling 320
SHADER = """#version 330
uniform sampler2D floor_tex, wall_tex, win1, win2;
uniform vec3 cam;  uniform int frame;
in vec2 p;  out vec4 colour;

// window centred at c along the wall: 150 wide, from height 120 to 250
vec4 win(float u, float y, float c) {
    vec2 uv = vec2((u - c) / 150 + 0.5, (y - 120) / 130);
    if (uv != clamp(uv, 0, 1)) return vec4(0);
    return frame == 0 ? texture(win1, uv) : texture(win2, uv);
}
void main() {
    vec3 dir = vec3((p.x - 450) / 500, (p.y - 260) / 500, 1);       // from the eye through this pixel
    float t = 1400 - cam.z;                                          // distance to: back wall,
    float side = (450 - sign(dir.x) * cam.x) / max(abs(dir.x), 1e-5);    // side wall,
    float down = (dir.y < 0 ? cam.y : 320 - cam.y) / max(abs(dir.y), 1e-5);   // floor or ceiling
    vec3 h = cam + dir * min(t, min(side, down));                    // the nearest one is what we see
    vec3 c;
    if (down < min(t, side))                                         // floor (tile 120 x 150) or dark ceiling
        c = dir.y < 0 ? texture(floor_tex, h.xz / vec2(120, 150)).rgb : vec3(0.12, 0.09, 0.08);
    else {                                                           // wall (tile 170 wide) with windows
        bool s = side < t;  float u = s ? h.z : h.x;
        vec4 w = s ? win(u, h.y, 350) + win(u, h.y, 850) : win(u, h.y, -230) + win(u, h.y, 230);
        c = mix(texture(wall_tex, vec2(u / 170, h.y / 320)).rgb, w.rgb, w.a) * (s ? 0.82 : 1.0);
    }
    colour = vec4(c * max(0.6, 1 - (h.z - cam.z) / 3000), 1);       // far away = a bit darker
}
"""


# a picture as a graphics-card texture; walls / floor repeat, windows don't
def _texture(ctx, img, repeat):
    img = img.convert("RGBA").transpose(Image.FLIP_TOP_BOTTOM)
    tex = ctx.texture(img.size, components=4, data=img.tobytes())
    if repeat:
        tex.build_mipmaps()        # no shimmer far away
    else:
        tex.wrap_x = tex.wrap_y = ctx.CLAMP_TO_EDGE
    return tex


class Room:
    def __init__(self):
        ctx = arcade.get_window().ctx
        self.program = ctx.program(vertex_shader=VERTEX, fragment_shader=SHADER)
        self.quad = geometry.quad_2d(size=(900, 500), pos=(450, 250))
        floor = Image.open(PIC + "Floor.jpg")
        self.textures = [_texture(ctx, floor.crop((0, 6, *floor.size)), True),     # cut the orange top line
                         _texture(ctx, Image.open(PIC + "Wall.jpg"), True),
                         _texture(ctx, trim(PIC + "Window1.png"), False),
                         _texture(ctx, trim(PIC + "Window2.png"), False)]
        for i, name in enumerate(("floor_tex", "wall_tex", "win1", "win2")):
            self.program[name] = i

    # draw the room seen from Sam's eye; t = time, for swapping the windows
    def draw(self, cx, eye, cz, t):
        for i, tex in enumerate(self.textures):
            tex.use(i)
        self.program["cam"] = (cx, eye, cz)
        self.program["frame"] = int(t / WINDOW_SWAP) % 2
        self.quad.render(self.program)
