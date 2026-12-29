#include <stdio.h>
#define ROWS 2
#define COLS 3

void mirror_matrix(int matrix[][COLS], int mirrored[][COLS],
                   int rows);

int main(void)
{
    int matrix[ROWS][COLS];
    int mirrored[ROWS][COLS];

    // Read the matrix
    mirror_matrix(matrix, mirrored, ROWS);
    // Print the mirrored matrix

    return 0;
}

void mirror_matrix(int matrix[][COLS], int mirrored[][COLS],
                   int rows)
{
    // Mirror the matrix
}
