from mypytable import MyPyTable

def dataset_deep_copy(table):
    """ copies a mypytable object for editing, so if certain rows are deleted (if program deletes rows with NA), the original object
        is still available that contains the NA values
    
    Parameters: 
        table (mypytable object): an object from the mypytable class, used to copy from

    Returns:
        object: a mypytable object that is a deep copy of another mypytable object passed into the method

    """
    copied_col_names = []
    copied_data = []

    
    for item in table.column_names:
        copied_col_names.append(item)
    
    for row in table.data:
        copied_data.append(row)

    new_dataset = MyPyTable(copied_col_names, copied_data)

    return new_dataset


def get_frequency(column):
    """creates a dictionary for the frequency of each unique value in a list
    
    Parameters:
        column (list): a list that contains any values, so this method can find the frequency  of each unique value in the list

    Returns:
        dictionary: a dictionary that has each unique value in the column parameter as a key, and the number of times the unique value appears in the 
                    column paramater list

    """    
    freq = {}

    for value in column:
        if value in freq:
            freq[value] += 1
        else:
            freq[value] = 1

    return freq


def remove_missing_rows_of_attribute(table, attributes):
    """ removes all rows that contain NA values in specific columns
    
    Parameters:
        table (object): the dataset used to find NA values
        attributes (list of str): the names of the columns looked at to see if they contain any NA values

    Returns:
        list: all rows that contain NA values in either column specified in the attributes parameter, which can later by dropped by the programmer

    """   
    attribute_indexes = [] 
    for column_name in attributes:
        attribute_indexes.append(table.column_names.index(column_name))


    na_value_rows = []
    for position, row in enumerate(table.data):
        has_na = False
        for index in attribute_indexes:
            if row[index] == "NA":
                has_na = True

        if has_na:
            na_value_rows.append(position)
        
    return na_value_rows


def group_values_per_attribute(keys, vals):
    """ creates a dictionary that divides values depending on their corresponding other value
        (ex: considering model year and mpg, the model year is the key, and all the mpg values that appear for that model year are the values as a list)
    
    Parameters:
        keys (list of str/int): a list that contains all unique values in a dataset column
        vals (list of str/int): a list that contains all values in a dataset column

    Returns:
        dictionary: a dictionary that sections all values (vals) with a corresponding attribute (keys)

    """
    grouped_val = {}

    for key in range(len(keys)):
        if keys[key] not in grouped_val:
            grouped_val[keys[key]] = []
        grouped_val[keys[key]].append(vals[key])

    return grouped_val