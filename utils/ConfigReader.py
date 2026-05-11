from configparser import ConfigParser

config = ConfigParser()
config.read('config.ini')

#config.get("basic info")
# print(config.get("basic info", "browserName"))
#
# print(config.get("mobile", "executionOS"))

def readConfig(section, key):
    config = ConfigParser()
    config.read('config.ini')
    return config.get(section, key)
print(readConfig('basic info', 'URL'))