# 2026-12-24 swap: Dad's riding lesson "give the horse its head" (Rob's own words, in memory since 2026-12-14, never scheduled).
# Replaces the Thu 2027-01-07 17:52 knowledge-economy quote card (+ Threads/Bluesky 18:30 and pin 09:15). Same post uuids.
from cards import *
import icons17
import os
OUT = '/home/claude/social/out/2027-01-04'
os.makedirs(OUT, exist_ok=True)
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))

# Photo of Rob on a horse. Crop to Rob and the horse only (children in the left background are cut out).
src = ImageOps.exif_transpose(Image.open('/home/claude/social/photos/DSC_1291.jpg')).convert('RGB')
crop = src.crop((2350, 400, 5900, 3950))
crop.save(f'{OUT}/_horse_crop.jpg', quality=92)
cover_slide(f'{OUT}/thu-horse-1.jpg', 'From my dad', 'My dad’s riding lesson: give the horse its head.',
            photo=f'{OUT}/_horse_crop.jpg', pan=(0.5, 0.25))
rn = icons17.reins()
slides = [
    ('Too many messages', 'A rider who sends too many messages down the reins confuses the horse.', ''),
    ('So', 'Loosen up.', 'Let the horse make some of the decisions.'),
    ('What happens', 'You get better results.', ''),
    ('In a classroom', 'Over-instructing does the same thing to kids.', 'Give them room to make some of the decisions.'),
    ('In a school', 'Leaders, the same goes for your staff.', 'Stop sending messages down the reins. Trust them.'),
]
for i, (k, t, b) in enumerate(slides, start=2):
    art_slide(f'{OUT}/thu-horse-{i}.jpg', i, 7, k, t, b, rn)
end_slide(f'{OUT}/thu-horse-7.jpg', 7, 7, 'Give the horse its head.',
          'My dad had a saying for everything. I share lessons like these in my keynotes and school workshops.', 'Speaking: link in bio')
add_art(f'{OUT}/thu-horse-7.jpg', rn.resize((400, 316)), (W - 480, 900))
os.remove(f'{OUT}/_horse_crop.jpg')
print('ok')
