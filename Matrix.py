# Matrix Operations in Python

def create_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = list(map(int, input(f"Enter elements of row {i+1}: ").split()))
        if len(row) != cols:
            raise ValueError("Number of elements in row does not match the number of columns")
        matrix.append(row)
    return matrix

def display_matrix(matrix):
    for row in matrix:
        print("\t".join(map(str, row)))

def transpose_matrix(matrix):
    return [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]

def sum_rows_columns(matrix):
    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0]))]
    return row_sums, col_sums

def multiply_matrices(A, B):
    if len(A[0]) != len(B):
        raise ValueError("Cannot multiply: number of columns in A must equal number of rows in B")
    result = [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
    return result

# Main Program
if __name__ == "__main__":
    print("Matrix Operations Program")
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print("Enter elements of first matrix:")
    matrix1 = create_matrix(rows, cols)

    print("\nOriginal Matrix:")
    display_matrix(matrix1)

    print("\nTransposed Matrix:")
    display_matrix(transpose_matrix(matrix1))

    row_sums, col_sums = sum_rows_columns(matrix1)
    print("\nSum of each row:", row_sums)
    print("Sum of each column:", col_sums)

    # Optional multiplication
    choice = input("\nDo you want to multiply this matrix with another? (yes/no): ").lower()
    if choice == "yes":
        rows2 = int(input("Enter number of rows for second matrix: "))
        cols2 = int(input("Enter number of columns for second matrix: "))
        print("Enter elements of second matrix:")
        matrix2 = create_matrix(rows2, cols2)

        try:
            product = multiply_matrices(matrix1, matrix2)
            print("\nProduct of Matrices:")
            display_matrix(product)
        except ValueError as e:
            print(e)
