import asyncio
import math
import random
from pyscript import document, when

canvas = document.getElementById("sahne")
ctx = canvas.getContext("2d")
durum = document.getElementById("durum")
mesaj_input = document.getElementById("mesaj-input")

mesaj = "Mutlu Yıllar 2027!"
RENKLER = ["#ff4d4d", "#ffd700", "#4dd2ff", "#55efc4", "#ff85c0"]

# Üçgen katmanlar: (tepe_x, tepe_y, genislik, yukseklik, renk)
katmanlar = [
    (400, 315, 260, 140, "#145a32"),
    (400, 230, 210, 125, "#196f3d"),
    (400, 155, 150, 110, "#1e8449"),
]

# LED sıraları: (sol_x, sag_x, y, led_sayisi)
siralar = [
    (370, 430, 205, 4),
    (350, 450, 245, 6),
    (355, 445, 295, 6),
    (325, 475, 335, 8),
    (345, 455, 385, 7),
    (305, 495, 430, 10),
]

# Hediye kutuları: (x, y, genislik, yukseklik, kutu_renk, kurdele_renk)
hediyeler = [
    (315, 496, 42, 34, "#c0392b", "#ffd700"),
    (442, 495, 46, 38, "#2980b9", "#ecf0f1"),
    (478, 519, 30, 24, "#8e44ad", "#f1c40f"),
]

# Gökyüzü yıldızları (ağaç ve üst yazı bölgesine denk gelmez)
yildizlar = []
while len(yildizlar) < 25:
    x, y = random.randint(20, 780), random.randint(20, 480)
    if not (250 < x < 550 and y > 100) and not (180 < x < 620 and y < 85):
        yildizlar.append((x, y, random.randint(1, 2)))

# LED listesi (toplam 41 LED) ve kar taneleri
ledler = []
for x1, x2, y, adet in siralar:
    for i in range(adet):
        lx = x1 + (x2 - x1) * i / (adet - 1)
        ledler.append((lx, y, RENKLER[len(ledler) % len(RENKLER)]))

karlar = [[random.randint(0, 800), random.randint(0, 505)] for _ in range(45)]


# --- YARDIMCI FONKSİYONLAR ---
def daire(x, y, r, renk):
    ctx.fillStyle = renk
    ctx.beginPath()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()


def ucgen(tx, ty, w, h, renk):
    ctx.fillStyle = renk
    ctx.beginPath()
    ctx.moveTo(tx, ty)
    ctx.lineTo(tx - w / 2, ty + h)
    ctx.lineTo(tx + w / 2, ty + h)
    ctx.closePath()
    ctx.fill()


def agacta_mi(x, y):
    for tx, ty, w, h, _ in katmanlar:
        if ty <= y <= ty + h and abs(x - tx) <= (w / 2) * (y - ty) / h:
            return True
    return False


# --- TIKLAMA VE MESAJ OLAYLARI ---
@when("click", "#sahne")
def tikla(event):
    r = canvas.getBoundingClientRect()
    x = (event.clientX - r.left) * 800 / r.width
    y = (event.clientY - r.top) * 650 / r.height
    if agacta_mi(x, y) and len(ledler) < 200:
        ledler.append((x, y, random.choice(RENKLER)))


@when("click", "#guncelle-btn")
def mesaj_guncelle(event):
    global mesaj
    mesaj = mesaj_input.value.strip() or "Mutlu Yıllar 2027!"


@when("keydown", "#mesaj-input")
def enter_bas(event):
    if event.key == "Enter":
        mesaj_guncelle(event)


# --- ANA DÖNGÜ ---
durum.textContent = "Hazır! Ağaca tıklayınca yeni LED eklenir."
sayac = 0

while True:
    sayac += 1

    # Gökyüzü ve yıldızlar
    ctx.fillStyle = "#0b162c"
    ctx.fillRect(0, 0, 800, 650)
    for x, y, r in yildizlar:
        daire(x, y, r, "#fff3b0")

    # Karlı zemin ve gövde
    ctx.fillStyle = "#eef5ff"
    ctx.fillRect(0, 505, 800, 145)
    ctx.fillStyle = "#5c3a21"
    ctx.fillRect(375, 455, 50, 70)

    # Çam ağacı ve LED kabloları
    for tx, ty, w, h, renk in katmanlar:
        ucgen(tx, ty, w, h, renk)
    ctx.strokeStyle = "#0e2b1d"
    ctx.lineWidth = 2
    for x1, x2, y, _ in siralar:
        ctx.beginPath()
        ctx.moveTo(x1, y)
        ctx.lineTo(x2, y)
        ctx.stroke()

    # Tepe yıldızı
    ctx.fillStyle = "#ffd700"
    ctx.beginPath()
    for i in range(10):
        aci = math.radians(-90 + i * 36)
        r = 28 if i % 2 == 0 else 12
        px, py = 400 + r * math.cos(aci), 140 + r * math.sin(aci)
        if i == 0:
            ctx.moveTo(px, py)
        else:
            ctx.lineTo(px, py)
    ctx.closePath()
    ctx.fill()

    # Hediye kutuları
    for x, y, w, h, renk, kurdele in hediyeler:
        ctx.fillStyle = renk
        ctx.fillRect(x, y, w, h)
        ctx.fillStyle = kurdele
        ctx.fillRect(x + w / 2 - 3, y, 6, h)
        ctx.fillRect(x, y + h / 2 - 3, w, 6)

    # Yazılar
    ctx.textAlign = "center"
    ctx.fillStyle = "#ffd700"
    ctx.font = "bold 32px Arial"
    ctx.fillText(mesaj, 400, 65)
    ctx.fillStyle = "#1b365d"
    ctx.font = "italic 16px Arial"
    ctx.fillText("Ağaca tıkla: Yanıp sönen LED ekle!", 400, 595)

    # Yanıp sönen LED'ler (hızı değiştirmek için 4 sayısını değiştir)
    for i, (lx, ly, renk) in enumerate(ledler):
        if (i + sayac // 4) % 2 == 0:
            ctx.globalAlpha = 0.35
            daire(lx, ly, 11, renk)
            ctx.globalAlpha = 1
            daire(lx, ly, 5, renk)
        else:
            ctx.globalAlpha = 0.25
            daire(lx, ly, 5, renk)
    ctx.globalAlpha = 1

    # Kar yağışı
    for kar in karlar:
        kar[1] += 2
        if kar[1] > 505:
            kar[0], kar[1] = random.randint(0, 800), 0
        daire(kar[0], kar[1], 3, "#ffffff")

    await asyncio.sleep(0.08)
