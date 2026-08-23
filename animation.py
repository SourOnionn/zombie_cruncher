import pygame

class Animation:
    def __init__(self, sheet_path, frame_width, frame_height, frame_duration=0.1, scale=1, loop=True):
        sheet = pygame.image.load(sheet_path).convert_alpha()
        sheet_width, sheet_height = sheet.get_size()

        self.frames = []
        frame_count = sheet_width // frame_width

        scaled_width = int(frame_width * scale)
        scaled_height = int(frame_height * scale)

        for i in range(frame_count):
            frame = pygame.Surface((frame_width, frame_height), pygame.SRCALPHA)
            source_rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)
            frame.blit(sheet, (0, 0), source_rect)

            if scale != 1:
                frame = pygame.transform.scale(frame, (scaled_width, scaled_height))

            self.frames.append(frame)

        self.frame_width = scaled_width
        self.frame_height = scaled_height

        self.frame_duration = frame_duration
        self.current_frame = 0
        self.timer = 0.0

        self.loop = loop
        self.finished = False

    def update(self, dt):
        if self.finished:
            return

        self.timer += dt
        if self.timer >= self.frame_duration:
            self.timer = 0.0

            if self.current_frame + 1 < len(self.frames):
                self.current_frame += 1
            elif self.loop:
                self.current_frame = 0
            else:
                self.finished = True

    def get_current_frame(self):
        return self.frames[self.current_frame]

    def reset(self):
        self.current_frame = 0
        self.timer = 0.0
        self.finished = False