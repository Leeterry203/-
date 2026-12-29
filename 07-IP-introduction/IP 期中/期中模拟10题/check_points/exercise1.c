#include <stdio.h>
int main(){
    int i;
    int score[4];
    for(i=0;i<4;i++){
        scanf("%d",&score[i]);
    }
    int total=0;
    double average;
    for(i=0;i<4;i++){
        total+=score[i];
    }
    average=1.0*total/4;
    printf("%d\n",total);
    printf("%.2f",average);
    return 0;

}