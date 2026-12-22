import datetime

import books
import fines
import members

loanDays = 14
maxActiveLoans = 3


def findActiveLoan(library, bookId, memberId):
    result = None
    # the first open loan is the one to close
    for loan in library['loans']:
        if loan['bookId'] == bookId and loan['memberId'] == memberId:
            if loan['returnedOn'] is None:
                if result is None:
                    result = loan
    # tell the user when nothing matched
    if result is None:
        print('Error: member %s does not hold book %s' % (memberId, bookId))
    return result


def countActiveLoans(library, memberId):
    result = 0
    # closed loans do not count
    for loan in library['loans']:
        if loan['memberId'] == memberId:
            if loan['returnedOn'] is None:
                result = result + 1
    return result


def listOverdueLoans(library, today):
    result = []
    # keep the open loans that are at least one day late
    for loan in library['loans']:
        if loan['returnedOn'] is None:
            lateDays = fines.countLateDays(loan, today)
            if lateDays is not None:
                if lateDays > 0:
                    result.append(loan)
    return result


def checkMemberLate(library, memberId, today):
    result = False
    # one late book is enough
    for loan in listOverdueLoans(library, today):
        if loan['memberId'] == memberId:
            result = True
    return result


def borrowBook(library, bookId, memberId, today):
    result = None
    # both records have to exist
    book = books.findBook(library, bookId)
    member = members.findMember(library, memberId)
    # lend the book only if every condition holds
    if book is not None and member is not None:
        if countActiveLoans(library, memberId) < maxActiveLoans:
            if not checkMemberLate(library, memberId, today):
                if books.countAvailable(library, book) > 0:
                    dueDate = today + datetime.timedelta(days=loanDays)
                    result = {
                        'bookId': bookId,
                        'memberId': memberId,
                        'dueOn': dueDate.isoformat(),
                        'returnedOn': None,
                    }
                    library['loans'].append(result)
                else:
                    print('Error: no copy of %s is available' % book['title'])
            else:
                print('Error: %s has an overdue book' % member['name'])
        else:
            print('Error: %s already holds %d books' % (member['name'], maxActiveLoans))
    return result


def returnBook(library, bookId, memberId, today):
    result = None
    loan = findActiveLoan(library, bookId, memberId)
    # close the loan and hand back the fine
    if loan is not None:
        loan['returnedOn'] = today.isoformat()
        result = fines.calculateFine(loan, today)
    return result


def formatOverdue(library, today):
    loanLines = []
    # one line per late book
    for loan in listOverdueLoans(library, today):
        loanLines.append('%s holds %s, due %s, fine %d' % (
            loan['memberId'], loan['bookId'], loan['dueOn'], fines.calculateFine(loan, today)))
    result = 'No overdue loans'
    # replace the default text if there is something to show
    if loanLines:
        result = '\n'.join(loanLines)
    return result
