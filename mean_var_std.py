import numpy as np

def calculate(list):
    my_list = np.array(list)
    # if list has less than 9 elements, raise error
    if np.size(my_list) < 9:
        raise ValueError("List must contain nine numbers.")

    # reshape array into 3x3
    new_list = my_list.reshape((3,3))

    # create data structure
    calculations = {
        'mean': [],
        'variance': [],
        'standard deviation': [],
        'max': [],
        'min': [],
        'sum': [],
    }

    # calculate stats
    calculations['mean'].append(np.mean(new_list, axis=0).tolist())
    calculations['mean'].append(np.mean(new_list, axis=1).tolist())
    calculations['mean'].append(float(np.mean(new_list)))

    calculations['variance'].append(np.var(new_list, axis=0).tolist())
    calculations['variance'].append(np.var(new_list, axis=1).tolist())
    calculations['variance'].append(float(np.var(new_list)))

    calculations['standard deviation'].append(np.std(new_list, axis=0).tolist())
    calculations['standard deviation'].append(np.std(new_list, axis=1).tolist())
    calculations['standard deviation'].append(float(np.std(new_list)))

    calculations['min'].append(np.min(new_list, axis=0).tolist())
    calculations['min'].append(np.min(new_list, axis=1).tolist())
    calculations['min'].append(int(np.min(new_list)))

    calculations['max'].append(np.max(new_list, axis=0).tolist())
    calculations['max'].append(np.max(new_list, axis=1).tolist())
    calculations['max'].append(int(np.max(new_list)))

    calculations['sum'].append(np.sum(new_list, axis=0).tolist())
    calculations['sum'].append(np.sum(new_list, axis=1).tolist())
    calculations['sum'].append(int(np.sum(new_list)))

    return calculations