# Robot Framework Mini App

Kucuk bir "Odak Listesi" uygulamasi. Python standart kutuphanesi ile calisan bir web/API sunucusu ve Robot Framework ile yazilmis kabul testleri icerir.

## Kurulum

Robot Framework kurulu degilse:

```bash
python3 -m pip install -r requirements.txt
```

## Uygulamayi calistir

```bash
python3 app.py
```

Tarayicida ac:

```text
http://localhost:8000
```

## Robot Framework testlerini calistir

Ayrı bir terminalde:

```bash
python3 -m robot tests
```

Testler uygulama sunucusunu kendisi baslatir ve HTTP API uzerinden temel akislari dogrular.
