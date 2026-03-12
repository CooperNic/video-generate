import qrcode

download_url = "https://disk.yandex.ru/xxx"  # ссылка на скачивание
img = qrcode.make(download_url)
img.save("./video_qr.png")
