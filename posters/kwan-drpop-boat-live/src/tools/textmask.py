import numpy as np
from PIL import Image, ImageFilter
im = Image.open('photo_crop.png').convert('RGB')
a = np.asarray(im).astype(np.float32)
H, W = a.shape[:2]
L = 0.299*a[...,0] + 0.587*a[...,1] + 0.114*a[...,2]
# local background estimate: large median-ish blur
bgL = np.asarray(Image.fromarray(L.astype(np.uint8)).filter(ImageFilter.GaussianBlur(25))).astype(np.float32)
dark = (bgL - L) > 28
m = np.zeros((H, W), bool)
# text column region
reg = np.zeros((H, W), bool); reg[30:500, 25:470] = True; reg[40:115, 25:500] = True; reg[500:715, 25:420] = True
m |= dark & reg
# explicit shapes: ribbon box, decorative lines
m[635:705, 40:395] = True        # ribbon
m[40:225, 52:63] = True          # vertical line left of KWAN
m[255:268, 60:190] = True        # line above headline
m[476:490, 60:140] = True        # line under Nauta text
# exclude subject (person/boat) to keep hand/arm
subj = np.asarray(Image.open('mask_birefnet-massive.png').convert('L')) > 100
mm = Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(5))
mm = np.asarray(mm) > 0
mm &= ~subj
Image.fromarray((mm*255).astype(np.uint8)).save('textmask.png')
# preview
prev = a.copy(); prev[mm] = prev[mm]*0.3 + np.array([0,255,0])*0.7
Image.fromarray(prev.astype(np.uint8)).crop((0,0,560,760)).save('check_textmask.jpg', quality=85)
