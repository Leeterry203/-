#include <stdio.h>
#define MAX_READINGS 100

double average_three(double left, double current, double right)
{
    double average;
    average=1.0*(left+current+right)/3;
    return average;
    // Return the average of the three values
}

int main(void)
{
    int n,i;
    double readings[MAX_READINGS], smoothed[MAX_READINGS];
    scanf("%d",&n);
    for( i=0;i<n;i++){
        scanf("%lf",&readings[i]);
    }
    // Read the input
    if(n==1){printf("%.2f\n",readings[0]);return 0;}
    else{
        for(i=0;i<n;i++){
            if(i==0){
                smoothed[0]=1.0*(readings[0]+readings[1])/2;
            }
            else if(i==n-1){
                smoothed[n-1]=1.0*(readings[n-1]+readings[n-2])/2;
            }
            else{
                smoothed[i]=average_three(readings[i-1],readings[i],readings[i+1]);
            }
        }

    }
    // Smooth the readings
    int first=1;
    for( i=0;i<n;i++){
        if(first){
        printf("%.2f",smoothed[i]);
        first=0;
       }
       else{
         printf(" %.2f",smoothed[i]);
       }
    }
    printf("\n");
    // Print the results
    return 0;
}
