#include <stdio.h>
int main(){
    double brightness;
    int premode;
    scanf("%lf %d",&brightness,&premode);
    if(brightness<30.0){premode=1;}
    if(brightness>70.0){premode=0;}
    if(premode==1){
        printf("Mode: DARK\n");
    }
    else if(premode==0){
        printf("Mode: LIGHT\n");
    }
    return 0;
}