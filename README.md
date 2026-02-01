# Работа на Google Disk'е
 __Этот проект нужен для того, чтобы облегчить работу с `Google Disk'ом`.__

## Установка проекта
Для установки этого проекта скачайте `среду разработки` (у меня [Visual Studio Code](https://code.visualstudio.com/download)) и после установите все файлы, кроме token_drive_v3.pickle и credentials.json.

## Запуск
Для запуска проекта нужна версия `python 3` (у меня 3.10.2, на более новых/старых может не работать). После этого введите в консоль:
```
python название_файла.py 
```

## Работа с файлами
Всего для работы на Google Disk `четыре` файла: `create_folder`, `download_files`, `get_files_url`, `upload_files`.

`create_folder` — файл, нужный для того, чтобы __создавать папку__ на `Google Disk`. Пример:
```
python create_folder --folder_name(не обязательно) Folder_name(название папки)
```

`download_files` — файл, нужный для того, чтобы __скачивать файлы__ из `Google Disk` в папку `Downloads`. Пример:
```
python download_files --folder_id(обязательно) 1c-yBIE9QuueDhCU46cVumV0a6yo78jCU(ID папки)
```

`get_files_url` — файл, нужный для того, чтобы __находить ссылки__ на __файлы в `Google Disk`__. Пример:
```
python get_files_url --folder_id(обязательно) 1c-yBIE9QuueDhCU46cVumV0a6yo78jCU(ID папки)
```

`upload_files` — файл, нужный для того, чтобы __загружать файлы__ на `Google Disk`. Пример:
```
python upload_files --folder_id(обязательно) 1c-yBIE9QuueDhCU46cVumV0a6yo78jCU(ID папки)
```

## Как найти ID папки в Google Disk?
Это значение используется почти везде, и его нужно найти самому.

Для того чтобы найти ID нужно создать папку. После этого зайдите на Google Disk и в папку. В адрессной строке будет ID (выделенно синим):

<img width="597" height="26" alt="image" src="https://github.com/user-attachments/assets/61d141f8-e8e5-4001-9d24-30ea3f1e46c5" />

## Что нужно создать сделать, чтобы всё заработало?
Для начала, создайте [проект на Google Disk](https://developers.google.com/workspace/drive/api/quickstart/python?hl=ru).

Введите в консоль `pip install -r requirements.txt` для установки пакетов.

Закиньте файлы, которые хотите закинуть на диск, в папку `for_upload`.

## Аргументы
Ранее, Вы могли видеть их. Они нужны для того, чтобы можно было указать какой-то __параметр__ не __изменяя код__.

Они выглядят как `--folder_id` и тд.

Их можно сокращать: `--folder_id` в `-f` и тд.

После того как Вы указали аргумент нужно вести значение:
```
--folder_id 1c-yBIE9QuueDhCU46cVumV0a6yo78jCU
```

Иногда, их можно __не указывать__, например как в файле `create_folder`.

## Цель
Проект был написан для обучения работы с python и Google Disk на онлайн-курсе для разработчиков [`buro20`](https://buro20.ru)
