import configparser

config = configparser.RawConfigParser()
config.read(".\\configurations\\config.ini")

# import os
# config.read(os.path.join(os.getcwd(), "configurations", "config.ini"))
class ReadConfig:

    @staticmethod
    def getBaseUrl():
        url = config.get("common info","BASE_URL")
        return url

print("Config sections:", config.sections())
