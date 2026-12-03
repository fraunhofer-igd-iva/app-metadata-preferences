def format_float(f, rjust):
    temp = "{0:.3f}".format(f)
    temp = temp[1:] if temp[0] == '0' else temp
    return f'${temp.rjust(rjust)}$'
