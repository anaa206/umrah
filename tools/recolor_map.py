# Recolours the illustrated Haram map to the app palette (ivory, deep olive #294C3E, brass gold).
import cv2, numpy as np, sys
im = cv2.imread(sys.argv[1])
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV_FULL).astype(np.float32)
H = hsv[..., 0] * 360 / 255; S = hsv[..., 1] / 255; V = hsv[..., 2] / 255
def band(x, a, b, soft):  # 1 inside [a,b], fading out over `soft`
    return np.clip(np.minimum((x - a + soft) / soft, (b + soft - x) / soft), 0, 1)
# 1) warm peach paper -> ivory
w = band(H, 12, 52, 8) * np.clip((V - 0.70) / 0.1, 0, 1) * np.clip((0.35 - S) / 0.1, 0, 1)
S = S * (1 - 0.72 * w)
# 2) olive greens (arrows, title, pills, labels) -> deep green #294C3E
w = band(H, 52, 84, 5) * np.clip((S - 0.25) / 0.1, 0, 1) * np.clip((0.80 - V) / 0.08, 0, 1)
w = np.maximum(w, band(H, 44, 52, 3) * np.clip((0.55 - V) / 0.08, 0, 1) * np.clip((S - 0.25) / 0.1, 0, 1))
H = H * (1 - w) + 155 * w; S = S * (1 - w) + np.minimum(S, 0.55) * w; V = V * (1 - 0.32 * w)
# 2b) pale yellow-green glow (green-light zone fill) -> pale app green
w = band(H, 52, 140, 6) * np.clip((V - 0.78) / 0.06, 0, 1) * np.clip((S - 0.08) / 0.06, 0, 1)
H = H * (1 - w) + 150 * w; S = S * (1 - 0.25 * w)
# 3) bright greens (start line, green-light zone) -> app green, a little calmer
w = band(H, 84, 140, 8) * np.clip((S - 0.15) / 0.1, 0, 1)
H = H * (1 - w) + 150 * w; S = S * (1 - 0.15 * w); V = V * (1 - 0.12 * w)
# 4) the Safa and Marwah rock: slightly muted
w = band(H, 15, 40, 6) * np.clip((S - 0.4) / 0.1, 0, 1)
S = S * (1 - 0.22 * w)
out = np.dstack([H % 360 * 255 / 360, np.clip(S, 0, 1) * 255, np.clip(V, 0, 1) * 255]).astype(np.uint8)
out = cv2.cvtColor(out, cv2.COLOR_HSV2BGR_FULL)
out = cv2.resize(out, (1000, 1000), interpolation=cv2.INTER_AREA)
cv2.imwrite(sys.argv[2], out, [cv2.IMWRITE_JPEG_QUALITY, 85])
