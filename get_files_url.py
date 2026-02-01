from os import walk, path
from upload_files import find_existing_files
from GoogleDrive import service
import argparse


def main():
    parser = argparse.ArgumentParser(description="Этот файл получает ссылки на файлы с диска.")


    params = {
        'role': 'reader',
        'type': 'anyone'
    }

    for root, dirs, files in walk('for_upload'):
        for filename in files:
            file_id = find_existing_files()[filename]

            response_permisson = service.permissions().create(fileId=file_id,body=params).execute()
            # print(response_permisson)

            response_share_link = service.files().get(fileId=file_id,fields='webViewLink').execute()
            print("Ссылка на файл ", response_share_link["webViewLink"])


if __name__ == "__main__":
    main()
