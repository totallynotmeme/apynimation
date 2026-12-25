# /apynimation/crash_handler.py
# tries to prevent instant crashes on exception and formats errors nicely
# v0.0.0-indev  /  use current commit as the version

import traceback
import pygame as pg


# when i test stuff and don't clean it up before committing
# BOLD = "\x1b[1m"
# UNBOLD = "\x1b[22m"


class Handler:
    def __init__(self):
        self.prev_blob = None
        self.repeats = -1

    def __repr__(self):
        return f"<Crash handler>"

    def __enter__(self):
        ...

    def __exit__(self, exc_type, exc_object, exc_traceback):
        if exc_type is None:
            return False
        frames = traceback.extract_tb(exc_traceback)
        blob = []
        for i in frames:
            blob.append(i.lineno)
            # for some reason traceback frames had ._line instead of ._lines in py v3.11
            # either way this is just unused spaghetti code.
            # offset = len(i._lines) - len(i._lines.lstrip())
            # prefix = i.line[:i.colno-offset]
            # suffix = i.line[i.end_colno-offset:]
            # where = i.line[i.colno-offset : i.end_colno-offset]
            # print(f"    {i.name}:{i.lineno} {prefix}{BOLD}{where}{UNBOLD}{suffix}")
        if blob == self.prev_blob:
            self.repeats += 1
            line = f"^^^ previous exception repeated {self.repeats} times"
            if self.repeats > 1:
                line = "\x1b[F" + line # move up one line
            print(line)
            return True
        self.prev_blob = blob
        self.repeats = 0
        traceback.print_exception(exc_object)
        return True


class WindowHandler(Handler):
    active = True
    # drawing "something is creating script errors".
    # hmm i feel like i've seen this before
    col_1 = pg.Color(255, 200, 40)
    col_2 = pg.Color("white")
    font = pg.font.SysFont("arial", 15)
    txt = font.render("Something is creating script errors, please check the console", True, "black")
    del font
    rect = txt.get_rect().inflate(20, 20)
    rect.move_ip(20, 20)
    shadow_rect = rect.copy().move(4, 4)

    def __init__(self, window):
        super().__init__()
        self.window = window
        self.t = -1
        window.add(self)

    def step(self, t=0):
        self.t -= self.window.dt

    def draw(self, target):
        if self.t > 0:
            # some number math magic to make the color pulse
            t = (self.t % 0.5) / 0.5
            f = (t - max(t*2 - 1, 0)) * 2
            color = WindowHandler.col_1.lerp(WindowHandler.col_2, f)
            # actually drawing the thing
            pg.draw.rect(target, "black", WindowHandler.shadow_rect)
            pg.draw.rect(target, color, WindowHandler.rect)
            target.blit(WindowHandler.txt, (20, 20))

    def __exit__(self, *args, **kwargs):
        if super().__exit__(*args, **kwargs):
            # Whoops you have to put the CD in your computer!
            self.t = 5
        return True
