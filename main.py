<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Python Yılbaşı Kartı 2027</title>

  <link rel="stylesheet" href="https://pyscript.net/releases/2026.7.3/core.css" />
  <script type="module" src="https://pyscript.net/releases/2026.7.3/core.js"></script>

  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 12px;
      padding: 16px;
      background: #071021;
      color: #eef5ff;
      font-family: Arial, sans-serif;
    }
    canvas {
      width: 100%;
      max-width: 800px;
      height: auto;
      border-radius: 12px;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
      cursor: crosshair;
      background: #0b162c;
    }
    .panel {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 8px;
      width: 100%;
      max-width: 800px;
    }
    #mesaj-input {
      flex: 1;
      min-width: 220px;
      padding: 10px 12px;
      border-radius: 8px;
      border: 1px solid #2b436e;
      background: #0e1d38;
      color: #ffffff;
      font-size: 14px;
    }
    #guncelle-btn {
      padding: 10px 18px;
      border: none;
      border-radius: 8px;
      background: #ffd700;
      color: #0b162c;
      font-weight: bold;
      cursor: pointer;
    }
    #guncelle-btn:hover { background: #ffe44d; }
    #durum {
      margin: 0;
      font-size: 13px;
      color: #9cb6e0;
      text-align: center;
    }
  </style>
</head>
<body>
  <canvas id="sahne" width="800" height="650"></canvas>

  <div class="panel">
    <input
      id="mesaj-input"
      type="text"
      maxlength="40"
      placeholder="Yılbaşı mesajını yaz (ör. Mutlu Yıllar 2027!)"
    />
    <button id="guncelle-btn" type="button">Mesajı Güncelle</button>
  </div>

  <p id="durum">Python yükleniyor, birkaç saniye sürebilir...</p>

  <script type="py" src="./main.py"></script>
</body>
</html>
