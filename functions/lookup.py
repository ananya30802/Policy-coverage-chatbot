def lookupValue(table, gaps, column):
    return [table[gap['coverageType']] for gap in gaps]
