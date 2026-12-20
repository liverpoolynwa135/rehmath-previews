"""AI-enhance preview photos: EDSR x2 super-resolution, light denoise, local contrast,
gentle sharpening and a touch of brightness/saturation. Output ~1920px wide JPEGs.
Usage: python3 enhance.py <in.jpg> [<in2.jpg> ...]   (overwrites in place, keeps *.orig.jpg)"""
import cv2, sys, os, time, shutil
import numpy as np

MODEL = os.environ.get("SR_MODEL", os.path.join(os.path.dirname(__file__), "FSRCNN_x2.pb"))
TARGET_W = 1920
sr = cv2.dnn_superres.DnnSuperResImpl_create()
sr.readModel(MODEL)
sr.setModel("edsr" if "EDSR" in MODEL else "fsrcnn", 2)


def upscale(img):
    h, w = img.shape[:2]
    if w >= TARGET_W:
        return img
    # tile to keep memory/time sane
    tile, pad = 320, 12
    out = np.zeros((h * 2, w * 2, 3), np.uint8)
    for y in range(0, h, tile):
        for x in range(0, w, tile):
            y0, x0 = max(0, y - pad), max(0, x - pad)
            y1, x1 = min(h, y + tile + pad), min(w, x + tile + pad)
            up = sr.upsample(img[y0:y1, x0:x1])
            oy, ox = (y - y0) * 2, (x - x0) * 2
            th, tw = min(tile, h - y) * 2, min(tile, w - x) * 2
            out[y * 2:y * 2 + th, x * 2:x * 2 + tw] = up[oy:oy + th, ox:ox + tw]
    return out


def polish(img):
    img = cv2.fastNlMeansDenoisingColored(img, None, 3, 3, 7, 21)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=1.4, tileGridSize=(8, 8)).apply(l)
    img = cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)
    blur = cv2.GaussianBlur(img, (0, 0), 1.2)
    img = cv2.addWeighted(img, 1.35, blur, -0.35, 0)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.08, 0, 255)
    hsv[..., 2] = np.clip(hsv[..., 2] * 1.03 + 3, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


for p in sys.argv[1:]:
    t = time.time()
    orig = p.replace(".jpg", ".orig.jpg")
    if not os.path.exists(orig):
        shutil.copy(p, orig)
    img = cv2.imread(orig)
    img = upscale(img)
    img = polish(img)
    if img.shape[1] > TARGET_W:
        img = cv2.resize(img, (TARGET_W, round(img.shape[0] * TARGET_W / img.shape[1])), interpolation=cv2.INTER_AREA)
    cv2.imwrite(p, img, [cv2.IMWRITE_JPEG_QUALITY, 84, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
    print(f"{p}: {img.shape[1]}x{img.shape[0]} {os.path.getsize(p)//1024}KB {time.time()-t:.0f}s", flush=True)
