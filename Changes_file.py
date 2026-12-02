print("\nDEBUG - EXPOSURE COMPARISON")
print("DataFrame columns:")
print(working.columns.tolist())

print("\nColumn names with representations:")
for col in working.columns:
    print(repr(col))

print("\nDataFrame index names:")
print(working.index.names)

print("\nDataFrame shape:")
print(working.shape)
