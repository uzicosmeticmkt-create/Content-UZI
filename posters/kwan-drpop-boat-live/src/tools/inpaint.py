import numpy as np, onnxruntime as ort
from PIL import Image
sess = ort.InferenceSession('lama.onnx')
img = np.asarray(Image.open('photo_crop.png').convert('RGB')).astype(np.float32)
mask = (np.asarray(Image.open('textmask.png')) > 0).astype(np.float32)
out = img.copy()
def run(x0, y0):
    crop = out[y0:y0+512, x0:x0+512] / 255.0
    mk = mask[y0:y0+512, x0:x0+512]
    r = sess.run(None, {'image': crop.transpose(2,0,1)[None].astype(np.float32),
                        'mask': mk[None, None].astype(np.float32)})[0][0].transpose(1,2,0)
    if r.max() <= 1.5: r = r*255
    r = np.clip(r, 0, 255)
    m3 = mk[..., None]
    out[y0:y0+512, x0:x0+512] = r*m3 + out[y0:y0+512, x0:x0+512]*(1-m3)
    print('range', r.min(), r.max())
run(0, 0)
mask[0:512, 0:512] = 0   # already filled
run(0, 230)
Image.fromarray(out.astype(np.uint8)).save('photo_clean.png')
Image.fromarray(out.astype(np.uint8)).crop((0,0,560,760)).save('check_clean.jpg', quality=88)
