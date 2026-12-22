def addBook(library, bookId, title, author, copies):
    result = None
    # check the values before storing the book
    if bookId.strip() and title.strip() and author.strip():
        if copies >= 1:
            if bookId not in library['books']:
                result = {'bookId': bookId, 'title': title, 'author': author, 'copies': copies}
                library['books'][bookId] = result
            else:
                print('Error: book %s already exists' % bookId)
        else:
            print('Error: book %s needs at least one copy' % bookId)
    else:
        print('Error: book id, title and author cannot be empty')
    return result


def findBook(library, bookId):
    result = None
    # look up the book by id
    try:
        result = library['books'][bookId]
    except KeyError:
        print('Error: book %s does not exist' % bookId)
    return result


def countAvailable(library, book):
    result = book['copies']
    # every open loan takes one copy from the shelf
    for loan in library['loans']:
        if loan['bookId'] == book['bookId']:
            if loan['returnedOn'] is None:
                result = result - 1
    return result


def parseCopies(copiesText):
    result = None
    # the number comes from the user as text
    try:
        result = int(copiesText)
    except ValueError:
        print('Error: %s is not a valid number of copies' % copiesText)
    return result


def formatBooks(library):
    bookLines = []
    # one line per book
    for book in library['books'].values():
        availableCopies = countAvailable(library, book)
        bookLines.append('%s: %s by %s, %d/%d available' % (
            book['bookId'], book['title'], book['author'], availableCopies, book['copies']))
    result = 'No books'
    # replace the default text if there is something to show
    if bookLines:
        result = '\n'.join(bookLines)
    return result
