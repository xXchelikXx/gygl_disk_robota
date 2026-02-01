from Google import Create_Service, MediaFileUpload
from GoogleDrive import service
import argparse


def main():
    parser = argparse.ArgumentParser(description="Этот файл создает папку на диске.")
    parser.add_argument("-f", "--folder_name", help="Введите имя папки", default="Folder")
    args = parser.parse_args()


    folder_name = args.folder_name
    file_metadata = {
        'name': folder_name,
        "mimeType": "application/vnd.google-apps.folder",
    }

    service.files().create(body=file_metadata, fields="id").execute()


if __name__ == "__main__":
    main()
