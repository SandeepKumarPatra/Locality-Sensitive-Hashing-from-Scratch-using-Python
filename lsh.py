import numpy as np


def creating_LSH_dictionary(points, no_of_hyperplanes):
    
    dimension = points.shape[1]

    # Generate random hyperplanes
    hyperplanes = np.random.normal(size=(no_of_hyperplanes, dimension))

    lsh_dict = {}

    for point in range(points.shape[0]):
        key = []
        var = points[point]

        for h in range(no_of_hyperplanes):
            wTx = np.dot(hyperplanes[h], var)

            if wTx >= 0:
                key.append(1)
            else:
                key.append(-1)

        key = tuple(key)

        if key not in lsh_dict:
            lsh_dict[key] = []

        lsh_dict[key].append(var)

    return lsh_dict, hyperplanes



def query_lsh(xq, lsh_dict, hyperplanes):

    no_of_hyperplanes = hyperplanes.shape[0]
    key = []

    for h in range(no_of_hyperplanes):
        wTx = np.dot(hyperplanes[h], xq)

        if wTx >= 0:
            key.append(1)
        else:
            key.append(-1)

    key = tuple(key)

    return lsh_dict.get(key, [])
