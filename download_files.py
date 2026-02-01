from os import walk, path
from Google import MediaIoBaseDownload
from io import BytesIO
from GoogleDrive import service
import os
import argparse


def main():
    parser = argparse.ArgumentParser(description="Этот файл загружает файлы с диска.")
    parser.add_argument("-f", "--folder_id", help="Введите айди папки", required = True)
    args = parser.parse_args()

    folder_id = args.folder_id

    os.makedirs("Downloads", exist_ok = True)

    results = service.files().list(
        pageSize=10,
        fields="files(id, name)",
        q=f"'{folder_id}' in parents"
    ).execute()
    existing_files = {item['name']: item['id'] for item in results.get('files', [])}
        
    for root, dirs, files in walk('for_upload'):
        for filename in files:
            file_id = existing_files[filename]

            request = service.files().get_media(fileId=file_id)
            filepath = os.path.join("Downloads", filename)
            fh = BytesIO()
            downloader = MediaIoBaseDownload(fh, request)
            done = False

            while done is False:
                status, done = downloader.next_chunk()
                print ("Download %d%%." % int(status.progress() * 100))

            fh.seek(0)

            with open(filepath, "wb") as file:
                file.write(fh.read())


if __name__ == "__main__":
    main()
