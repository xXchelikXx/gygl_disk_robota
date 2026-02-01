from Google import Create_Service


CLIENT_SECRET_FILE = 'credentials.json' # путь до файла с данными клиента, которого создавали ранее в кратком руковдстве 
API_NAME  = 'drive' # название API системы
API_VERSION = 'v3' # версия API системы
SCOPES = ['https://www.googleapis.com/auth/drive'] # Доступ к командам и действиям

service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
