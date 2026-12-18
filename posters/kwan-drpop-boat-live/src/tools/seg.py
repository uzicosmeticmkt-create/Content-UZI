import sys, time
from rembg import remove, new_session
from PIL import Image
model = sys.argv[1]
t=time.time()
s = new_session(model)
im = Image.open('photo_crop.png').convert('RGB')
out = remove(im, session=s, only_mask=True)
out.save(f'mask_{model}.png')
print(model, 'done', time.time()-t)
