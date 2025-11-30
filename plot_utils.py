import matplotlib.pyplot as plt

def create_freq_diagram(freq, attribute, title):
    """creates a frequency diagram
    
    Parameters: 
        freq (dictionary with keys of str/int, with values of int): dictionary of the frequency of each value in a list
        attribute (str): the name of the attribute list, used to be the title for the x-axis
        title (str): the name of the frequency diagram's title

    """
    plt.figure()

    plt.bar(freq.keys(), freq.values(), 0.45, align="center")
    plt.title(title)
    plt.xlabel(attribute)
    plt.ylabel("Count")

    plt.show()


def find_cutoffs(freq, bin_num):
    """ finds all "cutoff" values in a list of values (with equal ranges)
    
    Parameters:
        freq (dictionary with keys of str/int, with values of int): dictionary of the frequency of each value in a list
        bin_num: number of "bins" to divide the data into (cutoffs = bin_num + 1)

    Returns:
        List: a list that holds the vaues of the cutoff points calculated from the bin_num

    """
    is_na = True

    while is_na: # sets the max and min to the first non-NA key value in the dictionary, since the dictionary can contain NAs as part of the frequency
        for key in freq.keys():
            if type(key) != str:
                max = key 
                min = key
                is_na = False
            else: 
                pass

    for key in freq.keys(): # finds the min and max of all the keys
        try:
            if key > max: 
                max = key
            if key < min:
                min = key
        except TypeError: # in case a key is NA
            pass

    # calulates the cutoff points based on the number of bins given 
    width = (max - min) / bin_num
    cutoffs = [min + i * width for i in range(bin_num)]
    cutoffs.append(max)
    return cutoffs


def fill_cutoff_data(freq, bins):
    """fills a dictionary of each value that is in the range of the cutoff values.
    
    Parameters:
        freq (dictionary with keys of str/int, with values of int): dictionary of the frequency of each value in a list
        bins: number of "bins" to divide the data into (cutoffs = bins + 1)

    Returns:
        Dictionary: a dictionary that has the cutoff ranges as keys, and all values that are in the cutoff ranges as the values.

    Raises:
        TypeError: if the column value is a string instead of int (encounters NA), since the column value is used to divide data into the column ranges
    
    Notes:
        Calls the find_cutoffs method 
    """
    cutoff_pts = find_cutoffs(freq, bins)

    cutoff_vals = [0] * (len(cutoff_pts) - 1)
    new_frequency = {}
    index = 0

    while index < len(cutoff_pts) - 1:
        for key in freq.keys():
            try:
                if key >= cutoff_pts[index] and key < cutoff_pts[index + 1]: #ensures the key values are between the two cutoff points
                    cutoff_vals[index] += freq[key]
                elif key == cutoff_pts[index + 1]:

                    cutoff_vals[index] += freq[key]
            except TypeError:
                pass
        index += 1

    index = 0
    for value in cutoff_vals:
        new_frequency[str(cutoff_pts[index]) + "-" + str(cutoff_pts[index + 1])] = value # edits the names of the keys so they are a range between cutoffs, not just the cutoff value
        index += 1

    return new_frequency


def create_hist_diagram(col_data, attribute, title):
    """Creates a histogram diagram
    
    Parameters: 
        col_data (list): a list of all values in a specific column to graph
        attribute (str): the name of the x-axis
        title (str): the title of the histogram diagram

    """
    plt.figure()
    plt.hist(col_data, edgecolor = "black")

    plt.title(title)
    plt.xlabel(attribute)
    plt.ylabel("Count")
    
    plt.show()


def create_scatter_plot(x_data, y_data, x_attribute, y_attribute ,title):
    """Creates a scatterplot diagram
    
    Parameters:
        x_data (list): a list of all values for the x-axis
        y_data (list) a list of all values for the y-axis
        x_attribute (str): label for the x-axis
        y_attribute (str) label for the y-axis
        title (str): title of the scatterplot

    """
    plt.figure()
    plt.scatter(x_data, y_data)
    plt.tight_layout()
    plt.title(title)
    plt.xlabel(x_attribute)
    plt.ylabel(y_attribute)
    plt.show()


def create_box_plot(x_data, data, x_attribute, y_attribute, title):
    """Creates a boxplot 
    
    Parameters:
        x_data (list): all values used for the xticks 
        data (list of list of int): all values, each divided into lists of the corresponding x-data/x-ticks
        x_attribute (str): label for the x-axis
        y_attribute(str): label for the y-axis
        title(str): title of the boxplot

    """
    plt.figure()
    plt.boxplot(data, label=x_data)

    tick_locations = [] # gets the tick-locations so the x-tick names can be changed
    for index in range(len(x_data)):
        tick_locations.append(index + 1)

    plt.xticks(tick_locations, x_data) #changes the x-tick labels to the dictionary keys
    plt.xlabel(x_attribute)
    plt.ylabel(y_attribute)
    plt.title(title)
    plt.show()