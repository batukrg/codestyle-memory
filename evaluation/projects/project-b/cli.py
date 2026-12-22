import argparse
import datetime
import sys

import books
import fines
import loans
import members
import storage

commandArguments = {
    'add-book': ['bookId', 'title', 'author', 'copies'],
    'add-member': ['memberId', 'name'],
    'borrow': ['bookId', 'memberId'],
    'return': ['bookId', 'memberId'],
    'fines': ['memberId'],
    'books': [],
    'overdue': [],
}


def buildParser():
    result = argparse.ArgumentParser(prog='library')
    result.add_argument('--file', default='library.json')
    result.add_argument('--date', default=datetime.date.today().isoformat())
    subParsers = result.add_subparsers(dest='command', required=True)
    # every command only has positional arguments
    for commandName, argumentNames in commandArguments.items():
        commandParser = subParsers.add_parser(commandName)
        for argumentName in argumentNames:
            commandParser.add_argument(argumentName)
    return result


def runAddBook(library, options, today):
    result = None
    copies = books.parseCopies(options.copies)
    # store the book once the number is known
    if copies is not None:
        book = books.addBook(library, options.bookId, options.title, options.author, copies)
        if book is not None:
            result = 'Added book %s' % book['bookId']
    return result


def runAddMember(library, options, today):
    result = None
    member = members.addMember(library, options.memberId, options.name)
    # confirm only when the member was stored
    if member is not None:
        result = 'Added member %s' % member['memberId']
    return result


def runBorrow(library, options, today):
    result = None
    loan = loans.borrowBook(library, options.bookId, options.memberId, today)
    # confirm only when the loan was made
    if loan is not None:
        result = '%s borrowed %s' % (options.memberId, options.bookId)
    return result


def runReturn(library, options, today):
    result = None
    fine = loans.returnBook(library, options.bookId, options.memberId, today)
    # zero is a valid fine
    if fine is not None:
        result = '%s returned %s, fine %d' % (options.memberId, options.bookId, fine)
    return result


def runFines(library, options, today):
    result = None
    totalFine = fines.calculateMemberFines(library, options.memberId, today)
    # zero is a valid total
    if totalFine is not None:
        result = '%s owes %d' % (options.memberId, totalFine)
    return result


def runBooks(library, options, today):
    # show the whole catalog
    result = books.formatBooks(library)
    return result


def runOverdue(library, options, today):
    # show the late books of all members
    result = loans.formatOverdue(library, today)
    return result


commandRunners = {
    'add-book': runAddBook,
    'add-member': runAddMember,
    'borrow': runBorrow,
    'return': runReturn,
    'fines': runFines,
    'books': runBooks,
    'overdue': runOverdue,
}


def main(arguments):
    result = None
    options = buildParser().parse_args(arguments)
    today = fines.parseDate(options.date)
    # save and confirm only when the command worked
    if today is not None:
        library = storage.loadLibrary(options.file)
        if library is not None:
            message = commandRunners[options.command](library, options, today)
            if message is not None:
                if storage.saveLibrary(library, options.file) is not None:
                    print(message)
                    result = message
    return result


# a missing message means the command failed
if __name__ == '__main__':
    if main(sys.argv[1:]) is None:
        sys.exit(1)
