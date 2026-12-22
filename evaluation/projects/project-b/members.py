def addMember(library, memberId, name):
    result = None
    # check the values before storing the member
    if memberId.strip() and name.strip():
        if memberId not in library['members']:
            result = {'memberId': memberId, 'name': name}
            library['members'][memberId] = result
        else:
            print('Error: member %s already exists' % memberId)
    else:
        print('Error: member id and name cannot be empty')
    return result


def findMember(library, memberId):
    result = None
    # look up the member by id
    try:
        result = library['members'][memberId]
    except KeyError:
        print('Error: member %s does not exist' % memberId)
    return result
