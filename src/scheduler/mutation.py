import random
from data import load_data as ld
teams = ld.load_teams()
venues = ld.load_venues()

def swap_mutation(schedule):
    mutated = [match.copy() for match in schedule] 
    
    idx1 = random.randint(0, len(mutated) - 1)
    idx2 = random.randint(0, len(mutated) - 1)
    
    while idx1 == idx2:
        idx2 = random.randint(0, len(mutated) - 1)

    mutated[idx1][2], mutated[idx2][2] = mutated[idx2][2], mutated[idx1][2]
    mutated[idx1][3], mutated[idx2][3] = mutated[idx2][3], mutated[idx1][3]
    mutated[idx1][4], mutated[idx2][4] = mutated[idx2][4], mutated[idx1][4]
    mutated[idx1][5], mutated[idx2][5] = mutated[idx2][5], mutated[idx1][5]

    return mutated

def scramble_mutation(schedule):
    mutated = [match.copy() for match in schedule]
    size = len(mutated)

    if size < 2:
        return mutated

    start = random.randint(0, size - 2)
    end = random.randint(start + 1, size - 1)

    subset = mutated[start:end + 1]

    random.shuffle(subset)

    mutated[start:end + 1] = subset

    return mutated

def inversion_mutation(schedule):
    mutated = [match.copy() for match in schedule]
    size = len(mutated)

    if size < 2:
        return mutated

    start = random.randint(0, size - 2)
    end = random.randint(start + 1, size - 1)

    reversed_segment = list(reversed(mutated[start:end + 1]))
    mutated[start:end + 1] = reversed_segment

    return mutated
