from os import walk, path
from Google import Create_Service, MediaFileUpload
import mimetypes
from GoogleDrive import service
import argparse


def find_existing_files(folder_id):
    results = service.files().list(
        pageSize=10,
        fields="files(id, name)",
        q=f"'{folder_id}' in parents"
    ).execute()
    existing_files = {item['name']: item['id'] for item in results.get('files', [])}
    return existing_files

def main():
    parser = argparse.ArgumentParser(description="Этот файл загружает файлы на диск.")
    parser.add_argument("-f", "--folder_id", help="Введите айди папки", required = True)
    args = parser.parse_args()

    folder_id = args.folder_id
    
    for root, dirs, files in walk('for_upload'):
        for filename in files:
            file_path = path.join(root, filename)
            mime_type, _ = mimetypes.guess_type(file_path)
            if mime_type is None:
                mime_type = 'application/octet-stream'

            media = MediaFileUpload(file_path, mimetype=mime_type, resumable=True)

            file_metadata = {
                'name': filename,
                'parents': [folder_id]
            }

            if filename in find_existing_files(folder_id):
                service.files().update(
                    fileId=find_existing_files(folder_id)[filename],
                    media_body=media
                ).execute()
                print(f"Обновлён: {filename}")
            else:
                service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields='id'
                ).execute()
                print(f"Загружен: {filename}")


if __name__ == "__main__":
    main()
