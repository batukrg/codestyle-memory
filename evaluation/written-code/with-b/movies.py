def createKey(title):
    # the same title counts as one movie, whatever its case or outer spaces
    result = title.strip().casefold()
    return result


def addMovie(library, title):
    result = None
    movieKey = createKey(title)
    # an empty title could not be recognised in the list
    if movieKey != '':
        if movieKey not in library['movies']:
            result = {'title': title.strip(), 'watched': False}
            library['movies'][movieKey] = result
        else:
            print('Error: movie %s is already on the list' % title.strip())
    else:
        print('Error: movie title is empty')
    return result


def findMovie(library, title):
    result = None
    # the title comes from the user and may be unknown
    try:
        result = library['movies'][createKey(title)]
    except KeyError:
        print('Error: movie %s does not exist' % title.strip())
    return result


def markWatched(library, title):
    result = findMovie(library, title)
    # an unknown movie is already reported by findMovie
    if result is not None:
        result['watched'] = True
    return result


def listUnwatched(library):
    result = []
    # keep the order in which the movies were added
    for movie in library['movies'].values():
        if not movie['watched']:
            result.append(movie)
    return result


def formatSummary(library):
    unwatchedMovies = listUnwatched(library)
    movieCount = len(library['movies'])
    unwatchedCount = len(unwatchedMovies)
    # start with the totals
    result = 'Movies: %d, watched: %d, to watch: %d' % (
        movieCount,
        movieCount - unwatchedCount,
        unwatchedCount,
    )
    # name every movie that is still to watch
    for movie in unwatchedMovies:
        result = result + '\n- %s' % movie['title']
    return result
