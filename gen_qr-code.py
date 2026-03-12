import qrcode

download_url = "https://disk.yandex.ru/d/VLrk0wjOZ60Exw"  # ссылка на скачивание
img = qrcode.make(download_url)
img.save("./video_qr.png")
