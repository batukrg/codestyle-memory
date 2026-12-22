import json
import os

import movies


def createLibrary():
    # movies are stored by the key of their title
    result = {'movies': {}}
    return result


def isMovie(movieKey, movie):
    result = False
    # a wrong key would hide the movie from searches
    if isinstance(movie, dict):
        try:
            if isinstance(movie['title'], str) and isinstance(movie['watched'], bool):
                result = movieKey == movies.createKey(movie['title'])
        except KeyError:
            result = False
    return result


def isLibrary(content):
    result = False
    # one damaged movie makes the whole file unusable
    if isinstance(content, dict) and 'movies' in content:
        if isinstance(content['movies'], dict):
            result = True
            for movieKey, movie in content['movies'].items():
                if not isMovie(movieKey, movie):
                    result = False
    return result


def loadLibrary(filePath):
    result = None
    try:
        with open(filePath, encoding='utf-8') as libraryFile:
            content = json.load(libraryFile)
        # valid JSON can still hold something other than a movie list
        if isLibrary(content):
            result = content
        else:
            print('Error: file %s does not contain a valid movie list' % filePath)
    except FileNotFoundError:
        # nothing has been saved before the first use
        result = createLibrary()
    except ValueError:
        # covers broken JSON and text that is not UTF-8
        print('Error: file %s is corrupt' % filePath)
    except OSError:
        print('Error: file %s cannot be read' % filePath)
    return result


def saveLibrary(library, filePath):
    result = None
    temporaryPath = '%s.tmp' % filePath
    # replace the old file only after the new one is complete
    try:
        with open(temporaryPath, 'w', encoding='utf-8') as libraryFile:
            json.dump(library, libraryFile, indent=2)
        os.replace(temporaryPath, filePath)
        result = filePath
    except OSError:
        print('Error: file %s cannot be written' % filePath)
    return result
