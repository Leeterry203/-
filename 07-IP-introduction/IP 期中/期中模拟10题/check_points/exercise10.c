#include <stdio.h>
#define ROWS 2
#define COLS 3

void mirror_matrix(int matrix[][COLS], int mirrored[][COLS],
                   int rows);

int main(void)
{
    int matrix[ROWS][COLS];
    int mirrored[ROWS][COLS];
    int i;
    for(i=0;i<3;i++){
        scanf("%d", &matrix[0][i]);
    }
    for(i=0;i<3;i++){
        scanf("%d",&matrix[1][i]);
    }
    // Read the matrix
    mirror_matrix(matrix, mirrored, ROWS);
    int first=1;
    for(i=0;i<3;i++){
        
        if(first){
          printf("%d",mirrored[0][i]);
          first=0;
        }
        else{
            printf(" %d",mirrored[0][i]);
        }
       
    }
     printf("\n");
      int first2=1;
    for(i=0;i<3;i++){
       
        if(first2){
          printf("%d",mirrored[1][i]);
          first2=0;
        }
        else{
            printf(" %d",mirrored[1][i]);
        }
        
    }
    printf("\n");
    // Print the mirrored matrix

    return 0;
}

void mirror_matrix(int matrix[][COLS], int mirrored[][COLS],
                   int rows)
{    
    int i;
    int j=0;
    int k=0;
    for(i=2;i>=0;i--){
      mirrored[0][j]=matrix[0][i];
      j++;
    }
    for(i=2;i>=0;i--){
      mirrored[1][k]=matrix[1][i];
      k++;
    }
    // Mirror the matrix
}
