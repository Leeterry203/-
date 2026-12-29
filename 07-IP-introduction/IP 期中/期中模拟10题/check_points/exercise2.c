#include <stdio.h>
int main(){
    int number,volumn;
    scanf("%d %d",&number,&volumn);
    int need=0;
    int last=0;
    if(number%volumn!=0){
        need=number/volumn+1;
        last=number%volumn;
    }
    else{
        if(number==0){
            need=0;
            last=0;
        }
        else{
            need=number/volumn;
            last=volumn;
        }
    }
    printf("%d\n",need);
    printf("%d\n",last);
    return 0;
}