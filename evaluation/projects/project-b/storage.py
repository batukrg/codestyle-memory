import json
import os


def createLibrary():
    # books and members are found by id, loans stay in order
    result = {'books': {}, 'members': {}, 'loans': []}
    return result


def readLibrary(filePath):
    result = None
    # a damaged file must not be mistaken for an empty library
    try:
        with open(filePath, encoding='utf-8') as libraryFile:
            content = json.load(libraryFile)
        result = {
            'books': dict(content['books']),
            'members': dict(content['members']),
            'loans': list(content['loans']),
        }
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('Error: cannot read %s: %s' % (filePath, error))
    return result


def loadLibrary(filePath):
    result = None
    # start from scratch when nothing was saved yet
    if os.path.exists(filePath):
        result = readLibrary(filePath)
    else:
        result = createLibrary()
    return result


def saveLibrary(library, filePath):
    result = None
    folderPath = os.path.dirname(os.path.abspath(filePath))
    temporaryPath = os.path.join(folderPath, '%s.tmp' % os.path.basename(filePath))
    # write next to the target first so a crash cannot damage it
    try:
        if not os.path.isdir(folderPath):
            os.makedirs(folderPath)
        with open(temporaryPath, 'w', encoding='utf-8') as libraryFile:
            json.dump(library, libraryFile, indent=2)
        os.replace(temporaryPath, filePath)
        result = filePath
    except OSError as error:
        print('Error: cannot write %s: %s' % (filePath, error))
    return result
