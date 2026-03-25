# .gif
# .jpg
# .jpeg
# .png
# .pdf
# .txt
# .zip


def extension(a):
 if a.endswith(".gif") or a.endswith(".jpg") or a.endswith(".png") or a.endswith(".jpge"):
    if a.endswith(".gif"):
       a = a.removeprefix(".gif")
    print(f"Images/{a}")
 elif a.endswith(".pdf") or a.endswith(".zip"):
    a = a.removeprefix(".pdf",".zip")
    print(f"application/{a}")
 elif a.endswith("txt"):
    a = a.removeprefix(".txt")
    print(f"txt/{a}")
 else:
    print("application/octet-stream")

x = input("File Type: ")
extension(x)