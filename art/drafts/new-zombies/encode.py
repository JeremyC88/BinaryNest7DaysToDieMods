"""Encode two uninterrupted walk cycles from the rendered Blender frames."""
from pathlib import Path
import bpy
import sys

out = Path(__file__).resolve().parent/'local'
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.fps = 30
s.render.resolution_percentage = 100
s.render.resolution_x = 1024
s.render.resolution_y = 720
s.view_settings.view_transform = 'Standard'
s.render.image_settings.media_type = 'VIDEO'
s.render.image_settings.file_format = 'FFMPEG'
s.render.ffmpeg.format = 'MPEG4'
s.render.ffmpeg.codec = 'H264'
s.render.ffmpeg.constant_rate_factor = 'HIGH'
s.render.ffmpeg.ffmpeg_preset = 'GOOD'
s.render.ffmpeg.audio_codec = 'NONE'
test = '--test' in sys.argv
count = 6 if test else 106
frames = [out/'frames'/f'walk-{i:04d}.png' for i in range(1,count+1)]
assert all(f.is_file() for f in frames)
strips = s.sequence_editor_create().strips
for start in (1,count+1):
    strip = strips.new_image('Walk',str(frames[0]),channel=1,frame_start=start)
    for frame in frames[1:]:
        strip.elements.append(frame.name)
    strip.frame_final_duration = count
s.frame_start = 1
s.frame_end = count*2
s.render.filepath = str(out/('codec-check.mp4' if test else 'Glassback-walk.mp4'))
s.render.use_file_extension = False
bpy.ops.render.render(animation=True)
movie = bpy.data.movieclips.load(s.render.filepath)
print('Verified',movie.filepath,movie.frame_duration,movie.size[:],movie.fps)
assert movie.frame_duration==count*2 and movie.size[:]==(1024,720) and abs(movie.fps-30)<.01
