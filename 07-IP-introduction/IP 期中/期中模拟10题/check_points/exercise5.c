#include <stdio.h>
int main(){
    int sheetnumber,jobnumber;
    scanf("%d %d",&sheetnumber,&jobnumber);
    int i;
    int fenshu,zhangshu;
    int left=sheetnumber;
    int cnt=0;
    for(i=0;i<jobnumber;i++){
        scanf("%d %d",&fenshu,&zhangshu);
        if((left-fenshu*zhangshu)<0){
            continue;
        }
        else{
            left-=fenshu*zhangshu;
            cnt++;
        }
        if(left==0){break;}
    }
    printf("Completed jobs: %d\n",cnt);
    printf("Remaining paper: %d\n",left);
    return 0;
}