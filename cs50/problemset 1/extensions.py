file_name = input("File name: ").strip().lower()

media_type = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".txt": "text/plain",
    ".pdf": "application/pdf",
    ".zip": "application/zip"
}

result = "application/octet-stream"

for ext in media_type:
    if file_name.endswith(ext):
        result = media_type[ext]
        break

print(result)

