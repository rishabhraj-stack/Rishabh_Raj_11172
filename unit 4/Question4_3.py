# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np
def main():
    rng = np.random.default_rng(11172)
    one_dimensional = rng.integers(50, 251, size=120).astype(float)
    matrix = one_dimensional.reshape(30, 4)
    weekly_view = matrix.reshape(3, 10, 4)
    # Add a few invalid values to demonstrate median replacement.
    matrix[0, 0] = np.nan; matrix[8, 2] = np.nan
    print("30-day x 4-store matrix (NaN values are invalid):\n", matrix)
    print("\nRow sums (daily totals):", np.nansum(matrix, axis=1))
    print("Column means (store averages):", np.nanmean(matrix, axis=0))
    print("Column standard deviations:", np.nanstd(matrix, axis=0))
    print("Store with highest total (argmax):", int(np.nanargmax(np.nansum(matrix, axis=0))) + 1)
    print("\nWeek 1, Store 1 values:", weekly_view[0, :, 0])
    valid = matrix[~np.isnan(matrix)]
    threshold = np.percentile(valid, 90)
    print("90th percentile:", round(float(threshold), 2))
    print("Outliers above 90th percentile:", matrix[matrix > threshold])
    # Broadcasting: convert each store's values to percentage share of its total.
    totals = np.nansum(matrix, axis=0)
    shares = matrix / totals * 100
    print("\nPercentage share matrix (first 5 days):\n", np.round(shares[:5], 2))
    medians = np.nanmedian(matrix, axis=0)
    rows, cols = np.where(np.isnan(matrix)); matrix[rows, cols] = medians[cols]
    print("\nMasked values replaced with column medians:", medians)
    print("Cleaned matrix shape:", matrix.shape, "| Weekly view shape:", weekly_view.shape)
if __name__ == "__main__": main()
