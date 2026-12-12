def check_beginning(tab, n):
    while n > 0:
        if tab[n] > tab[n - 1]:
            return 'increasing', n
        if tab[n] < tab[n - 1]:
            return 'decreasing', n
        n -= 1
    return None, 0


def monotonicity(mono, start_index, tab):
    if mono == 'increasing':
        while (start_index > 0) and (tab[start_index] >= tab[start_index - 1]):
            start_index -= 1
        return 'decreasing', tab[start_index], start_index
    else:
        while (start_index > 0) and (tab[start_index] <= tab[start_index - 1]):
            start_index -= 1
        return 'increasing', tab[start_index], start_index


def find_extremes(values):
    i = len(values) - 1
    significant_values = [values[i]]
    significant_indexes = [i]

    mon, i = check_beginning(values, i)
    first_mon = mon
    if mon is None:
        return None, significant_values, significant_indexes

    while i >= 1:
        mon, significant_value, significant_index = monotonicity(mon, i, values)
        significant_values.append(significant_value)
        significant_indexes.append(significant_index)
        i = significant_index

    if 0 not in significant_indexes:
        significant_indexes.append(0)
        significant_values.append(values[0])

    return first_mon, significant_values, significant_indexes


def detect_trend(first_mon, significant_values):
    sv = significant_values
    if len(sv) < 4:
        return None

    if first_mon == 'increasing':
        if sv[1] > sv[3]:
            return 'uptrend'
        if sv[1] < sv[3] and sv[0] < sv[2]:
            return 'downtrend'
    elif first_mon == 'decreasing':
        if sv[1] > sv[3] and sv[0] > sv[2]:
            return 'uptrend'
        if sv[1] < sv[3]:
            return 'downtrend'
    return None


def check_trend(current_trend, tab):
    repetition, index = 1, 1
    if current_trend == 'uptrend':
        while (index < len(tab) - 2) and (tab[index] >= tab[index + 2]):
            repetition += 1
            index += 1
        if tab[index] < tab[index + 1]:
            return index, repetition
        else:
            return index + 1, repetition
    elif current_trend == 'downtrend':
        while (index < len(tab) - 2) and (tab[index] <= tab[index + 2]):
            repetition += 1
            index += 1
        if tab[index] > tab[index + 1]:
            return index, repetition
        else:
            return index + 1, repetition
    else:
        return 0, 0


def analyze_trend(values, min_extremes=4):
    if len(values) < 2:
        return None, None

    first_mon, significant_values, significant_indexes = find_extremes(values)
    trend = detect_trend(first_mon, significant_values)
    if trend is None:
        return None, None

    start, repetition = check_trend(trend, significant_values)
    if repetition + 1 < min_extremes:
        return None, None

    return trend, significant_indexes[start]
