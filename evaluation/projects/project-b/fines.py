import datetime

import members

dailyFine = 2
maxFine = 50


def parseDate(dateText):
    result = None
    # dates are kept as text in the year-month-day form
    try:
        result = datetime.date.fromisoformat(dateText)
    except (TypeError, ValueError):
        print('Error: %s is not a valid date' % dateText)
    return result


def countLateDays(loan, today):
    result = None
    dueDate = parseDate(loan['dueOn'])
    endDate = today
    # a closed loan stops counting on the day of the return
    if loan['returnedOn'] is not None:
        endDate = parseDate(loan['returnedOn'])
    # a negative difference means the book is early
    if dueDate is not None:
        if endDate is not None:
            result = max((endDate - dueDate).days, 0)
    return result


def calculateFine(loan, today):
    result = None
    lateDays = countLateDays(loan, today)
    # charge per day up to the maximum
    if lateDays is not None:
        result = lateDays * dailyFine
        if result > maxFine:
            result = maxFine
    return result


def calculateMemberFines(library, memberId, today):
    result = None
    # add up open and closed loans of the member
    if members.findMember(library, memberId) is not None:
        result = 0
        for loan in library['loans']:
            if loan['memberId'] == memberId:
                loanFine = calculateFine(loan, today)
                if loanFine is not None:
                    result = result + loanFine
    return result
