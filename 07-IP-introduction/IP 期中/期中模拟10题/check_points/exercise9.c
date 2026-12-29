#include <stdio.h>
#define MAX_SEATS 100

int can_book(const int seats[], int n, int start, int k)
{
    int i;
    if(start<0 || start+k>n){
        return 0;
    }

    for(i=start;i<start+k;i++){
        if(seats[i]!=0){
            return 0;
        }
    }
    return 1;
}

int main(void)
{
    int n, k;
    int seats[MAX_SEATS];
    scanf("%d %d",&n,&k);

    int i;
    for(i=0;i<n;i++){
        scanf("%d",&seats[i]);
    }

    int start=-1;
    int first=1;

    for(i=0;i<=n-k;i++){
        if(can_book(seats,n,i,k)){
            start=i;
            break;
        }
    }

    if(start!=-1){
        for(i=start;i<start+k;i++){
            seats[i]=1;
        }

        printf("%d\n",start+1);

        for(i=0;i<n;i++){
            if(first){
                printf("%d",seats[i]);
                first=0;
            }
            else{
                printf(" %d",seats[i]);
            }
        }
        printf("\n");
    }
    else{
        printf("Unavailable\n");
    }

    return 0;
}